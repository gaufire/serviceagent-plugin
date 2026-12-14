#!/usr/bin/env python3
"""Validate candidate inputs and optionally public metadata, never reviewer access."""
import argparse
import json
import urllib.error
import urllib.request
from pathlib import Path

from release_checks import AUTH, ISSUER, LOGO_URL, MCP_URL, READ_TOOLS, build_candidate, inspect_sources

ROOT = Path(__file__).resolve().parent.parent
APEX = "https://serviceagent.ai"
RESOURCE = ISSUER + "/.well-known/oauth-protected-resource"
AS_METADATA = ISSUER + "/.well-known/oauth-authorization-server"
VERSION = "2026-07-28"
UI = {
    "appointments_availability": "widget-calendar-preview",
    "booking_create": "widget-calendar-preview",
    "calls_list": "voice-agent-studio",
    "analytics_kpis": "onboarding-wizard",
    "workflows_list": "webhook-debugger",
}


def request(url, body=None, headers=None):
    req = urllib.request.Request(url, data=body, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            return response.status, response.headers, response.read(200_000)
    except urllib.error.HTTPError as exc:
        return exc.code, exc.headers, b""


def check_issuer(data):
    return (
        data["issuer"] == ISSUER
        and data["authorization_endpoint"] == AUTH["authorizationUrl"]
        and data["token_endpoint"] == AUTH["tokenUrl"]
        and {MCP_URL, APEX} <= set(data["protected_resources"])
        and "S256" in data["code_challenge_methods_supported"]
        and data["client_id_metadata_document_supported"] is True
        and "private_key_jwt" in data["token_endpoint_auth_methods_supported"]
        and {"ES256", "PS384"} <= set(data["token_endpoint_auth_signing_alg_values_supported"])
    )


def check_resource(data, target):
    return data["resource"] == target and ISSUER in data["authorization_servers"]


def check_card(data):
    auth = data["authentication"]
    tools = {t["name"]: t for t in data["tools"]}
    ui = {name: t.get("_meta", {}).get("ui", {}).get("resourceUri") for name, t in tools.items()}
    return (
        data["protocolVersion"] == VERSION and data["url"] == MCP_URL
        and data["transport"] == "streamable-http" and auth["type"] == "oauth2"
        and auth["protectedResourceMetadata"] == RESOURCE and auth["authorizationServerMetadata"] == AS_METADATA
        and len(tools) == len(data["tools"]) == 12
        and all(tools[name]["readOnlyHint"] is True for name in READ_TOOLS)
        and {k: v for k, v in ui.items() if v} == {k: "ui://serviceagent/" + v for k, v in UI.items()}
    )


def check_poppy(data):
    auth = data["auth"]
    hints = auth["scope_hints"]
    return (
        data["protocol_version"] == "1.0" and auth["issuer"] == ISSUER
        and any(api["type"] == "mcp" and api["url"] == MCP_URL for api in data["apis"])
        and isinstance(auth["scopes"], dict) and bool(hints) and set(hints) == set(auth["scopes"])
        and all(h["changes"] in ("none", "reversible", "irreversible")
                and isinstance(h["personal_data"], bool) for h in hints.values())
    )


def check_discovery(data):
    return (
        data["jsonrpc"] == "2.0" and data["id"] == "plugin-validate-1" and "error" not in data
        and data["result"]["resultType"] == "complete"
        and VERSION in data["result"]["supportedVersions"]
    )


def validate_live():
    errors = []
    body = json.dumps({
        "jsonrpc": "2.0", "id": "plugin-validate-1", "method": "server/discover",
        "params": {"_meta": {
            "io.modelcontextprotocol/protocolVersion": VERSION,
            "io.modelcontextprotocol/clientInfo": {"name": "serviceagent-plugin-validator", "version": "1.0"},
            "io.modelcontextprotocol/clientCapabilities": {},
        }},
    }).encode()
    headers = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json",
               "MCP-Protocol-Version": VERSION}
    checks = [
        ("issuer endpoints, CIMD, PKCE and signing metadata", AS_METADATA, check_issuer),
        ("MCP resource metadata", RESOURCE, lambda d: check_resource(d, MCP_URL)),
        ("apex resource metadata", APEX + "/.well-known/oauth-protected-resource", lambda d: check_resource(d, APEX)),
        ("Poppy issuer, MCP reference and scope hints", APEX + "/.well-known/poppy.json", check_poppy),
        ("server card: tool count, review reads and UI references", ISSUER + "/.well-known/mcp/server-card.json", check_card),
        ("anonymous server/discover", MCP_URL, check_discovery),
    ]
    for label, url, check in checks:
        try:
            status, _, raw = request(url, body, headers) if url == MCP_URL else request(url)
            if status != 200:
                errors.append(f"{label}: HTTP {status}")
            elif not check(json.loads(raw)):
                errors.append(f"{label}: metadata mismatch")
            else:
                print(f"[PASS][public] {label}")
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            errors.append(f"{label}: unavailable or invalid response ({type(exc).__name__})")
    try:
        status, response, _ = request(MCP_URL, body, {
            **headers, "Authorization": "Bearer plugin_validator_invalid_probe",
        })
        challenge = response.get("WWW-Authenticate", "")
        if (status != 401 or 'error="invalid_token"' not in challenge
                or f'resource_metadata="{RESOURCE}"' not in challenge):
            errors.append(f"synthetic invalid-token challenge mismatch (HTTP {status})")
        else:
            print("[PASS][public] synthetic invalid-token challenge")
    except (OSError, ValueError, AttributeError) as exc:
        errors.append(f"challenge unavailable ({type(exc).__name__})")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Check public discovery; no sign-in or tools.")
    parser.add_argument("--openai-zip", type=Path, help="Create a new hosted-only draft ZIP outside the repo.")
    parser.add_argument("--with-public-logo", action="store_true", help="Fetch and add the pinned publisher PNG.")
    args = parser.parse_args()
    if args.with_public_logo and not args.openai_zip:
        parser.error("--with-public-logo requires --openai-zip")
    errors, docs = inspect_sources(ROOT)
    for error in errors:
        print(f"[FAIL][offline] {error}")
    if errors:
        return 1
    print("[PASS][offline] Selected manifest, skill, review-case and packet checks.")
    if args.live:
        errors = validate_live()
        for error in errors:
            print(f"[FAIL][public] {error}")
        if errors:
            return 1
    else:
        print("[SKIP] Public metadata (use --live).")
    if args.openai_zip:
        try:
            logo = None
            if args.with_public_logo:
                status, _, logo = request(LOGO_URL)
                if status != 200:
                    print(f"[FAIL] Public logo HTTP {status}")
                    return 1
            digest = build_candidate(ROOT, args.openai_zip, docs, logo)
        except ValueError as exc:
            print(f"[FAIL] {exc}")
            return 1
        except OSError as exc:
            print(f"[FAIL] Cannot create new external ZIP ({type(exc).__name__}).")
            return 1
        print(f"[DRAFT] {args.openai_zip} SHA256 {digest}")
    print("[NOT VERIFIED] OAuth grant, tools, UI, client QA, portal access, assets, policies and approvals.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
