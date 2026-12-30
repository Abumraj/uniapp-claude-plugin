"""Build local previews only. No network access or publishing."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

ROOT = Path(__file__).resolve().parent
SERVER = "uniapp-study"
PROD = "https://uniappai.com/api/study-mcp"
STAGE = "https://staging.uniappai.com/api/study-mcp"


def encode(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode()


def package(target):
    if target not in ("claude", "claude-dev", "chatgpt"):
        raise ValueError(target)
    dev = target == "claude-dev"
    name = SERVER + ("-dev" if dev else "")
    url = STAGE if dev else PROD
    files = {"LICENSE": (ROOT / "LICENSE").read_bytes()}
    contract = (ROOT / "workflows/continuity.md").read_text(encoding="utf8")
    for path in (ROOT / "skills").glob("**/*.md"):
        text = path.read_text(encoding="utf8")
        if path.name == "SKILL.md" and not text.endswith(contract):
            raise ValueError(f"Shared instructions out of sync in {path}")
        if dev:
            text = text.replace(SERVER, name).replace(PROD, url)
            text = text.replace("description: ", "description: Staging tests only. ", 1)
        files[path.relative_to(ROOT).as_posix()] = text.encode()
    if target == "chatgpt":
        folder = ROOT / "packaging/chatgpt"
        for key in ("plugin.json", "mcp.json", "assets/icon.png", "assets/logo.png"):
            files[key] = (folder / key).read_bytes()
    else:
        files["assets/uniapp-icon.png"] = (ROOT / "assets/uniapp-icon.png").read_bytes()
        for key in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".mcp.json"):
            obj = json.loads((ROOT / key).read_bytes())
            if dev:
                if key == ".mcp.json":
                    obj["mcpServers"] = {name: {"type": "http", "url": url}}
                elif "plugins" in obj:
                    obj["name"] = "einsuma-dev"
                    obj["plugins"][0]["name"] = name
                    obj["plugins"][0]["description"] = "UniApp staging tests only."
                else:
                    obj.update(name=name, displayName="UniApp Study Dev",
                               description="For staging accounts and test records only.")
                    obj.pop("repository", None)
                    obj.pop("documentationUrl", None)
            files[key] = encode(obj)
    validate(files, target)
    return files


def validate(files, target):
    dev = target == "claude-dev"
    chat = target == "chatgpt"
    name = SERVER + ("-dev" if dev else "")
    url = STAGE if dev else PROD
    manifest = json.loads(files["plugin.json" if chat else ".claude-plugin/plugin.json"])
    servers = json.loads(files["mcp.json" if chat else ".mcp.json"])["mcpServers"]
    if manifest["name"] != name or list(servers) != [name] or servers[name]["url"] != url:
        raise ValueError("Unexpected connector or host")
    if chat:
        auth = servers[name]["extensions"]["com.openai"]["auth"]
        for field, suffix in [("authorizationUrl", "authorize"), ("tokenUrl", "token"), ("registrationUrl", "register")]:
            if auth[field] != "https://uniappai.com/oauth/" + suffix:
                raise ValueError("Wrong OAuth host or route")
    else:
        market = json.loads(files[".claude-plugin/marketplace.json"])
        if market["name"] != ("einsuma-dev" if dev else "einsuma") or [p["name"] for p in market["plugins"]] != [name]:
            raise ValueError("Marketplace mismatch")
    for path, data in files.items():
        if path.endswith("SKILL.md") and f"{name} connector at {url}".encode() not in data:
            raise ValueError(path)
        if (PROD if dev else STAGE).encode() in data:
            raise ValueError("Mixed environments")


if __name__ == "__main__":
    dest = ROOT / "dist"
    dest.mkdir(exist_ok=True)
    for target in ("claude", "claude-dev", "chatgpt"):
        files = package(target)
        info = json.loads(files.get("plugin.json") or files[".claude-plugin/plugin.json"])
        path = dest / f"{target}-{info['name']}-{info['version']}.zip"
        with ZipFile(path, "w", ZIP_DEFLATED) as archive:
            for key in sorted(files):
                archive.writestr(key, files[key])
        print(path)
