#!/usr/bin/env python3
"""
Validate ServiceAgent multi-host plugin manifests, skills, submission packets,
and (with --live) live MCP 2026-07-28 + Poppy 1.0 + OAuth CIMD endpoints.

Zero external dependencies (Python 3.9+ stdlib only).
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_MCP_URL = "https://process.serviceagent.ai/v1/mcp"
EXPECTED_ISSUER = "https://process.serviceagent.ai"

REQUIRED_MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".vscode-plugin/plugin.json",
    "plugin.json",
    ".mcp.json",
    "server.json",
    "glama.json",
]

EXPECTED_SKILLS = [
    "ai-receptionist-widget",
    "booking-calendar-agent",
    "customer-support-voice-agent",
    "website-chat-and-kb-setup",
]

EXPECTED_SUBMISSIONS = [
    "muse.md",
    "gemini.md",
    "claude.md",
    "openai.md",
    "grok-cursor.md",
]


def http_req(
    url: str,
    method: str = "GET",
    headers: Dict[str, str] | None = None,
    body: bytes | None = None,
    timeout: int = 10,
) -> Tuple[int, Dict[str, str], str]:
    req = urllib.request.Request(
        url,
        data=body,
        headers={"User-Agent": "ServiceAgentPluginValidator/1.0", **(headers or {})},
        method=method,
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return (
                resp.status,
                {k.lower(): v for k, v in resp.headers.items()},
                resp.read(200_000).decode("utf-8", errors="replace"),
            )
    except urllib.error.HTTPError as err:
        return (
            err.code,
            {k.lower(): v for k, v in err.headers.items()} if err.headers else {},
            err.read(50_000).decode("utf-8", errors="replace") if err.fp else "",
        )
    except Exception as exc:
        return 0, {}, f"{type(exc).__name__}: {exc}"


def validate_offline() -> List[str]:
    errors: List[str] = []

    for rel in REQUIRED_MANIFESTS:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"Missing manifest: {rel}")
            continue
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")
            continue
        if not isinstance(doc, dict):
            errors.append(f"Manifest {rel} must be a JSON object")
            continue
        if rel == "server.json":
            desc = doc.get("description", "")
            if not desc or len(desc) > 100:
                errors.append(f"server.json description must be 1..100 chars (got {len(desc)})")
            remotes = doc.get("remotes", [])
            if not any(r.get("url") == EXPECTED_MCP_URL for r in remotes if isinstance(r, dict)):
                errors.append(f"server.json missing remote URL {EXPECTED_MCP_URL}")

    for slug in EXPECTED_SKILLS:
        skill_path = ROOT / "skills" / slug / "SKILL.md"
        if not skill_path.is_file():
            errors.append(f"Missing skill: skills/{slug}/SKILL.md")
            continue
        text = skill_path.read_text(encoding="utf-8")
        m = re.match(r"^---\n([\s\S]*?)\n---\n", text)
        if not m:
            errors.append(f"Skill {slug} missing YAML frontmatter")
            continue
        fm = m.group(1)
        if f"name: {slug}" not in fm:
            errors.append(f"Skill {slug} frontmatter name must match folder slug '{slug}'")
        if "description:" not in fm:
            errors.append(f"Skill {slug} missing frontmatter description")

    for sub in EXPECTED_SUBMISSIONS:
        sub_path = ROOT / "submissions" / sub
        if not sub_path.is_file():
            errors.append(f"Missing Tier 1 submission packet: submissions/{sub}")
            continue
        text = sub_path.read_text(encoding="utf-8")
        if "https://process.serviceagent.ai/v1/mcp" not in text:
            errors.append(f"Submission packet submissions/{sub} missing canonical MCP URL")
        if re.search(r"sk_live_|sa_live_|password:\s*(?!<|\[|TBD|stored)[A-Za-z0-9!@#$%^&*]{8,}", text):
            errors.append(f"Submission packet submissions/{sub} may contain a plaintext secret")

    return errors


def validate_live() -> List[str]:
    errors: List[str] = []

    st, _, body = http_req(f"{EXPECTED_ISSUER}/.well-known/oauth-authorization-server")
    if st != 200:
        errors.append(f"OAuth AS metadata HTTP {st}")
    else:
        oas = json.loads(body)
        if not oas.get("client_id_metadata_document_supported"):
            errors.append("OAuth AS metadata missing client_id_metadata_document_supported=true")
        if "private_key_jwt" not in (oas.get("token_endpoint_auth_methods_supported") or []):
            errors.append("OAuth AS metadata missing private_key_jwt")
        algs = oas.get("token_endpoint_auth_signing_alg_values_supported") or []
        if "ES256" not in algs or "PS384" not in algs:
            errors.append(f"OAuth AS metadata missing ES256/PS384 signing algs: {algs}")
        if "https://serviceagent.ai" not in (oas.get("protected_resources") or []):
            errors.append("OAuth AS metadata protected_resources missing https://serviceagent.ai")

    discover_body = json.dumps({
        "jsonrpc": "2.0",
        "id": "plugin-validate-1",
        "method": "server/discover",
        "params": {
            "_meta": {
                "io.modelcontextprotocol/protocolVersion": "2026-07-28",
                "io.modelcontextprotocol/clientInfo": {"name": "serviceagent-plugin-validator", "version": "1.0"},
                "io.modelcontextprotocol/clientCapabilities": {},
            }
        },
    }).encode("utf-8")
    mcp_headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2026-07-28",
    }
    st_d, _, body_d = http_req(EXPECTED_MCP_URL, method="POST", headers=mcp_headers, body=discover_body)
    if st_d != 200:
        errors.append(f"MCP 2026-07-28 server/discover returned HTTP {st_d}")
    else:
        doc = json.loads(body_d)
        res = doc.get("result", {})
        if res.get("resultType") != "complete" or "2026-07-28" not in (res.get("supportedVersions") or []):
            errors.append(f"Unexpected server/discover payload: {res}")

    st_i, hdrs_i, _ = http_req(
        EXPECTED_MCP_URL,
        method="POST",
        headers={**mcp_headers, "Authorization": "Bearer plugin_validator_invalid_probe"},
        body=discover_body,
    )
    www = hdrs_i.get("www-authenticate", "")
    if st_i != 401 or 'error="invalid_token"' not in www or "resource_metadata=" not in www:
        errors.append(f"Invalid bearer token challenge failed: HTTP {st_i}; WWW-Authenticate={www}")

    st_card, _, body_card = http_req(f"{EXPECTED_ISSUER}/.well-known/mcp/server-card.json")
    if st_card != 200:
        errors.append(f"Server Card HTTP {st_card}")
    else:
        card = json.loads(body_card)
        if card.get("protocolVersion") != "2026-07-28":
            errors.append(f"Server Card protocolVersion is {card.get('protocolVersion')}, expected 2026-07-28")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate ServiceAgent multi-host plugin repository.")
    parser.add_argument("--live", action="store_true", help="Also probe live ServiceAgent MCP & OAuth endpoints.")
    args = parser.parse_args()

    offline_errors = validate_offline()
    if offline_errors:
        for err in offline_errors:
            print(f"[FAIL][offline] {err}")
        return 1
    print(f"[PASS][offline] {len(REQUIRED_MANIFESTS)} manifests, {len(EXPECTED_SKILLS)} skills, {len(EXPECTED_SUBMISSIONS)} submission packets validated.")

    if args.live:
        live_errors = validate_live()
        if live_errors:
            for err in live_errors:
                print(f"[FAIL][live] {err}")
            return 1
        print("[PASS][live] OAuth CIMD/private_key_jwt, MCP 2026-07-28 server/discover, RFC 6750 invalid_token, and Server Card verified live.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
