import copy
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import release_checks as checks
import validate


class CandidateTests(unittest.TestCase):
    def setUp(self):
        errors, self.docs = checks.inspect_sources(validate.ROOT)
        self.assertEqual(errors, [])
        self.extension = self.docs["plugin.json"]["extensions"]["com.openai"]

    def test_rejects_second_server_or_auth_headers(self):
        for field in ("mcp.json", ".mcp.json"):
            with self.subTest(field=field):
                docs = copy.deepcopy(self.docs)
                docs[field]["mcpServers"]["developer"] = {"command": "npx"}
                with self.assertRaises(ValueError):
                    checks.check_manifests(docs)
                del docs[field]["mcpServers"]["developer"]
                docs[field]["mcpServers"]["serviceagent"]["headers"] = {"custom": "value"}
                with self.assertRaises(ValueError):
                    checks.check_manifests(docs)

    def test_case_count_tool_and_prompt_guards(self):
        cases = self.extension["review"]["test_cases"]
        original = copy.deepcopy(cases)
        for key, value in (("tools_triggered", "tasks_create"), ("expected_behavior", ""),
                           ("prompt", original["negative"][0]["prompt"])):
            with self.subTest(key=key):
                cases["positive"][0][key] = value
                with self.assertRaises(ValueError):
                    checks.check_manifests(self.docs)
                cases["positive"][0] = original["positive"][0].copy()
        cases["negative"].pop()
        with self.assertRaises(ValueError):
            checks.check_manifests(self.docs)

    def test_listing_limits_and_unverified_declaration(self):
        self.extension["interface"]["shortDescription"] = "a" * 31
        with self.assertRaises(ValueError):
            checks.check_manifests(self.docs)
        self.extension["interface"]["shortDescription"] = "a" * 30
        self.extension["review"]["commerce"] = False
        with self.assertRaises(ValueError):
            checks.check_manifests(self.docs)

    def test_private_metadata_never_echoed(self):
        read = Path.read_text
        for value in ("private" + "@example.invalid", "orgId: private-test", "PASSWORD = private-test",
                      "credentials vault", "client_secret: private-test", "/Users/private-test"):
            def altered(path, **kwargs):
                data = read(path, **kwargs)
                return data + value if path.name == "claude.md" else data

            with self.subTest(value=value), patch.object(Path, "read_text", altered):
                errors, _ = checks.inspect_sources(validate.ROOT)
                self.assertEqual(errors, ["submissions/claude.md: possible private material"])

    def test_duplicate_keys_and_invalid_manifests(self):
        read = Path.read_text
        for value in ('{"a":1,"a":2}', '{"extensions":null}', '["not a manifest"]'):
            def altered(path, **kwargs):
                return value if path == validate.ROOT / "plugin.json" else read(path, **kwargs)

            with self.subTest(value=value), patch.object(Path, "read_text", altered):
                self.assertTrue(checks.inspect_sources(validate.ROOT)[0])

    def test_changed_publisher_asset_stops_packaging(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "candidate.zip"
            with self.assertRaisesRegex(ValueError, "public logo changed"):
                checks.build_candidate(validate.ROOT, out, self.docs, b"unexpected download")
            self.assertFalse(out.exists())

    def test_zip_is_reproducible_hosted_only_and_no_clobber(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "candidate.zip"
            digest = checks.build_candidate(validate.ROOT, out, self.docs)
            self.assertEqual(digest, checks.build_candidate(validate.ROOT, out.with_name("copy.zip"), self.docs))
            with self.assertRaises(FileExistsError):
                checks.build_candidate(validate.ROOT, out, self.docs)
            with self.assertRaises(ValueError):
                checks.build_candidate(Path(tmp), out.with_name("in-source.zip"), self.docs)
            with ZipFile(out) as archive:
                self.assertEqual(archive.namelist(), ["plugin.json", "mcp.json"])
                self.assertEqual(json.loads(archive.read("plugin.json")), self.docs["plugin.json"])
                servers = json.loads(archive.read("mcp.json"))["mcpServers"]
                self.assertEqual(list(servers), ["serviceagent"])
                auth = servers["serviceagent"]["extensions"]["com.openai"]["auth"]
                self.assertEqual(auth["client"], {"mode": "cimd"})
                self.assertEqual(auth["type"], "oauth")
                self.assertNotIn("extensions", self.docs["mcp.json"]["mcpServers"]["serviceagent"])


class DiscoveryTests(unittest.TestCase):
    def test_malformed_or_unavailable_metadata_fails_without_response_body(self):
        replies = [(200, {}, b"private-body"), (200, {}, b"[]"), TimeoutError()] * 3
        with patch.object(validate, "request", side_effect=replies), redirect_stdout(io.StringIO()):
            errors = validate.validate_live()
        self.assertEqual(len(errors), 7)
        self.assertNotIn("private-body", str(errors))

    def test_rejects_unrelated_or_error_discovery(self):
        rpc = {"id": "plugin-validate-1", "jsonrpc": "2.0",
               "result": {"resultType": "complete", "supportedVersions": [validate.VERSION]}}
        self.assertTrue(validate.check_discovery(rpc))
        self.assertFalse(validate.check_discovery(dict(rpc, id="other")))
        self.assertFalse(validate.check_discovery(dict(rpc, error={})))

    def test_poppy_requires_matching_issuer_and_complete_hints(self):
        doc = {"protocol_version": "1.0", "apis": [{"type": "mcp", "url": checks.MCP_URL}],
               "auth": {"issuer": checks.ISSUER, "scopes": {"x": "example"},
                        "scope_hints": {"x": {"changes": "none", "personal_data": True}}}}
        self.assertTrue(validate.check_poppy(doc))
        doc["auth"]["scopes"]["y"] = "missing hint"
        self.assertFalse(validate.check_poppy(doc))
        del doc["auth"]["scopes"]["y"]
        doc["auth"]["issuer"] = "https://example.invalid"
        self.assertFalse(validate.check_poppy(doc))


if __name__ == "__main__":
    unittest.main()
