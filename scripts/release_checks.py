"""Checks specific to the hosted workspace candidate, not a portal certification."""
import copy
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile, ZipInfo

ISSUER = "https://process.serviceagent.ai"
MCP_URL = ISSUER + "/v1/mcp"
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/"
# 360 x 360 PNG referenced by the publisher's Poppy metadata on 2026-12-14.
LOGO_URL = "https://serviceagent.ai/logo/SA-Logo.png"
LOGO_SHA256 = "b422ed45f581067a9aece009ea47141a120e06c9a58e54c1c42e00a69f0da6bf"
AUTH = {
    "type": "oauth",
    "authorizationUrl": ISSUER + "/authorize",
    "tokenUrl": ISSUER + "/v1/mcp/oauth2/token",
    "client": {"mode": "cimd"},
}
READ_TOOLS = {"leads_search", "companies_list", "tasks_list"}
SKILLS = ("ai-receptionist-widget", "booking-calendar-agent",
          "customer-support-voice-agent", "website-chat-and-kb-setup")
PACKETS = {
    "claude": "https://claude.com/docs/connectors/building/submission",
    "gemini": "https://developers.google.com/connected-apps/gpc/perform-the-steps",
    "grok-cursor": "https://grok.com/marketplace/submit-a-plugin",
    "muse": "https://platform.muse.ai/docs",
    "openai": "https://developers.openai.com/plugins/deploy/submission",
}
COMPAT = (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json")
MANIFESTS = (*COMPAT, ".vscode-plugin/plugin.json", ".claude-plugin/marketplace.json",
             "plugin.json", "mcp.json", ".mcp.json", "server.json", "glama.json")

# Public material does not need account identifiers or private handoff details.
# Report the offending filename only, never the matched value.
PRIVATE = re.compile(
    r"[\w.+-]+@[\w.-]+\.[a-z]{2,}|(?:sa|sk)_(?:live|test)_|-----BEGIN [\w ]*PRIVATE KEY"
    r"|(?:bearer\s+|eyJ)[\w.-]{10,}|1password|bitwarden|credential[s ]*vault|/Users/|/home/"
    r"|(?:org(?:anization)?[ _-]?id|workspace[ _-]?id|password|client[_-]?secret|access[_-]?token"
    r"|api[_-]?key|authorization|reviewer[_-]?instructions|test[_-]?credentials)[\"'`* ]*[:=]"
    r"|\borg_[a-z0-9_-]{6,}\b|[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}",
    re.I,
)


def object_only(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def check_listing(extension):
    interface = extension["interface"]
    for key, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000),
                       ("developerName", 80), ("category", 80)):
        value = interface[key]
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f"invalid listing {key}")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        value = interface[key]
        try:
            url = urlsplit(value)
        except ValueError:
            raise ValueError(f"invalid listing {key}") from None
        if (url.scheme != "https" or url.hostname not in {"serviceagent.ai", "help.serviceagent.ai"}
                or url.username is not None or len(value) > 1024):
            raise ValueError(f"invalid listing {key}")
    prompts = interface.get("defaultPrompt", [])
    if (not isinstance(prompts, list) or len(prompts) > 3 or len(set(prompts)) != len(prompts)
            or any(not isinstance(p, str) or not p.strip() or len(p) > 128 or "@" in p for p in prompts)):
        raise ValueError("invalid starter prompts")
    review = extension["review"]
    if set(review) != {"test_cases"}:
        raise ValueError("unreviewed declarations in review metadata")
    prompts = set()
    covered = set()
    for group, count in (("positive", 5), ("negative", 3)):
        cases = review["test_cases"][group]
        if not isinstance(cases, list) or len(cases) != count:
            raise ValueError(f"expected {count} {group} cases")
        for case in cases:
            required = ["description", "prompt"]
            if group == "positive":
                required += ["tools_triggered", "expected_behavior"]
            if any(not isinstance(case.get(k), str) or not case[k].strip() for k in required):
                raise ValueError(f"incomplete {group} case")
            prompt = case["prompt"].strip().casefold()
            if prompt in prompts:
                raise ValueError("duplicate review prompt")
            prompts.add(prompt)
            if group == "positive":
                covered.update(t.strip() for t in case["tools_triggered"].split(","))
    if covered != READ_TOOLS:
        raise ValueError("review cases must cover only the three fixture-backed read tools")


def check_manifests(docs):
    plugin = docs["plugin.json"]
    if plugin["$schema"] != SCHEMA + "plugin.schema.json":
        raise ValueError("portable plugin schema mismatch")
    version = plugin["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("invalid version")
    extension = plugin["extensions"]["com.openai"]
    if set(plugin["extensions"]) != {"com.openai"} or set(extension) != {"interface", "review", "publication"}:
        raise ValueError("unexpected plugin extensions or components")
    check_listing(extension)
    remote = {"type": "streamable-http", "url": MCP_URL}
    http = {"serviceagent": {"type": "http", "url": MCP_URL}}
    if docs["mcp.json"] != {"$schema": SCHEMA + "mcp.schema.json", "mcpServers": {"serviceagent": remote}}:
        raise ValueError("mcp.json must contain only the portable hosted server")
    if docs[".mcp.json"] != {"mcpServers": http} or docs[".vscode-plugin/plugin.json"]["servers"] != http:
        raise ValueError("compatibility config must contain only the hosted server")
    for path in COMPAT:
        if docs[path]["mcpServers"] != "./.mcp.json" or docs[path]["skills"] != "./skills/":
            raise ValueError(f"{path}: component reference mismatch")
    marketplace = docs[".claude-plugin/marketplace.json"]["plugins"]
    if len(marketplace) != 1 or marketplace[0]["source"] != "./":
        raise ValueError("Claude marketplace entry mismatch")
    for entry in [marketplace[0], *(docs[p] for p in (*COMPAT, ".vscode-plugin/plugin.json", "plugin.json"))]:
        if entry["name"] != "serviceagent" or entry["version"] != version or not entry["description"].strip():
            raise ValueError("plugin identity, version or description mismatch")
    registry = docs["server.json"]
    if (registry["remotes"] != [remote] or "packages" in registry
            or not 1 <= len(registry["description"].strip()) <= 100
            or registry["name"] != "io.github.gaufire/serviceagent-mcp"):
        raise ValueError("registry remote, name or description mismatch")


def inspect_sources(root: Path):
    errors, docs = [], {}
    paths = [*MANIFESTS, "smithery.yaml", "README.md",
             *(f"skills/{slug}/SKILL.md" for slug in SKILLS),
             *(f"submissions/{slug}.md" for slug in PACKETS)]
    for rel in paths:
        path = root / rel
        try:
            if path.resolve() != path.absolute():
                raise ValueError("symlinked input")
            text = path.read_text(encoding="utf-8")
            public_text = text
            if rel == "smithery.yaml":
                public_text = text.replace("serviceagentApiKey:\n        type: string", "").replace(
                    "SERVICEAGENT_API_KEY: config.serviceagentApiKey }", "")
            if PRIVATE.search(public_text):
                errors.append(f"{rel}: possible private material")
            if rel in MANIFESTS:
                doc = json.loads(text, object_pairs_hook=object_only)
                if not isinstance(doc, dict):
                    raise ValueError("expected object")
                if PRIVATE.search(json.dumps(doc, ensure_ascii=False)):
                    errors.append(f"{rel}: possible private JSON value")
                docs[rel] = doc
            elif rel == "smithery.yaml":
                if "type: stdio" not in text or "args: ['-y', '@serviceagent/mcp@1.5.0']" not in text:
                    errors.append("smithery.yaml: expected pinned developer stdio package")
            elif rel.startswith("skills/"):
                header = re.match(r"^---\nname: ([^\n]+)\ndescription: (\S[^\n]*)\n---\n", text)
                if not header or header[1] != path.parent.name or "@serviceagent/mcp@1.5.0" not in text:
                    errors.append(f"{rel}: invalid frontmatter or missing developer package boundary")
            else:
                required = [MCP_URL, "2026-12-11", "password-only login reached consent",
                            "5 synthetic contacts including Alex Rivera, 2 companies and 3 tasks"]
                if rel.startswith("submissions/"):
                    required += ["Draft — blocked", "Review cases — not run", "Before submission", PACKETS[path.stem]]
                if not all(item in text for item in required):
                    errors.append(f"{rel}: missing evidence, endpoint, source or gates")
        except (OSError, ValueError):
            errors.append(f"{rel}: missing, unreadable or invalid input")
    if not errors:
        try:
            check_manifests(docs)
        except (KeyError, TypeError, AttributeError, IndexError):
            errors.append("incomplete or malformed manifest fields")
        except ValueError as exc:
            errors.append(str(exc))
    return errors, docs


def build_candidate(root: Path, output: Path, docs, logo=None):
    """Use the validated snapshot only. Do not bundle the repository or its history."""
    if root.resolve() in output.resolve().parents or output.suffix != ".zip":
        raise ValueError("choose a new .zip path outside the repository")
    server = {**docs["mcp.json"]["mcpServers"]["serviceagent"],
              "extensions": {"com.openai": {"auth": AUTH}}}
    # OpenAI requires server extensions; the generic portable schema excludes them.
    plugin = copy.deepcopy(docs["plugin.json"])
    if logo is not None:
        if hashlib.sha256(logo).hexdigest() != LOGO_SHA256:
            raise ValueError("public logo changed; inspect before repackaging")
        interface = plugin["extensions"]["com.openai"]["interface"]
        interface["logo"] = interface["composerIcon"] = "./assets/logo.png"
    mcp = {**docs["mcp.json"], "mcpServers": {"serviceagent": server}}
    files = {name: (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode()
             for name, obj in (("plugin.json", plugin), ("mcp.json", mcp))}
    if logo is not None:
        files["assets/logo.png"] = logo
    with ZipFile(output, "x") as archive:
        for name, data in files.items():
            archive.writestr(ZipInfo(name), data)
    with ZipFile(output) as archive:
        if archive.namelist() != list(files) or any(archive.read(k) != v for k, v in files.items()):
            raise ValueError("candidate ZIP verification failed")
    return hashlib.sha256(output.read_bytes()).hexdigest()
