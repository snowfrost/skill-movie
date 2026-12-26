"""Build or check the bundle's two directory checksum lists. Requires PyYAML."""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "PACKAGE_MANIFEST.json"
HASHES = ROOT / "FILE_HASHES.sha256"
FORMAT = "sha256-sorted-posix-files-lf-v1"
IGNORE = {"Thumbs.db", ".DS_Store", "desktop.ini", "__pycache__"}


def tree_hash(folder: Path) -> str:
    """Hash UTF-8 lines of SHA-256, two spaces, relative path and LF."""
    if folder.is_symlink():
        raise ValueError(f"Refusing a linked skill folder: {folder}")
    total = hashlib.sha256()
    for path in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        relative = path.relative_to(folder)
        if IGNORE.intersection(relative.parts) or path.suffix in {".pyc", ".pyo"}:
            continue
        if path.is_symlink():
            raise ValueError(f"Refusing a link inside a skill: {path}")
        if not path.is_file():
            continue
        name = relative.as_posix()
        if "\n" in name or "\r" in name:
            raise ValueError(f"Unsupported filename: {name!r}")
        data = path.read_bytes()
        # Normalize newlines only for UTF-8 text, preserving binary assets.
        if b"\x00" not in data and b"\r\n" in data:
            try:
                data.decode("utf8")
            except UnicodeDecodeError:
                pass
            else:
                data = data.replace(b"\r\n", b"\n")
        digest = hashlib.sha256(data).hexdigest()
        total.update(f"{digest}  {name}\n".encode("utf8"))
    return total.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh both manifests after validation")
    args = parser.parse_args()
    package = json.loads(MANIFEST.read_text(encoding="utf-8-sig"))
    names = [item["name"] for item in package["skills"]]
    actual = sorted(p.parent.name for p in ROOT.glob("*/SKILL.md"))
    if sorted(names) != actual or package["entrypoint"] not in actual:
        raise SystemExit("Top-level skills differ. Review manifest names, categories and entrypoint.")
    changed = []
    hashes = []
    for item in package["skills"]:
        name = item["name"]
        folder = ROOT / name
        source = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
        if not source.startswith("---\n") or "\n---\n" not in source:
            raise SystemExit(f"Missing front matter in {name}")
        meta = yaml.safe_load(source.split("\n---\n", 1)[0][4:])
        if meta.get("name") != name or not isinstance(meta.get("description"), str):
            raise SystemExit(f"Invalid metadata in {name}")
        updated = dict(description=meta["description"].strip(), sha256=tree_hash(folder))
        if any(item.get(key) != value for key, value in updated.items()):
            changed.append(name)
        item.update(updated)
        hashes.append(f"{item['sha256']}  {name}\n")
    content = "".join(hashes)
    if package.get("hashFormat") != FORMAT or package.get("skillCount") != len(names):
        changed.append("hashFormat/skillCount")
    if not HASHES.is_file() or HASHES.read_text(encoding="utf8") != content:
        changed.append(HASHES.name)
    if not changed:
        print(f"Verified {len(names)} skills ({FORMAT}).")
        return 0
    if not args.write:
        print("Manifest mismatch: " + ", ".join(changed))
        return 1
    package.update(hashFormat=FORMAT, skillCount=len(names),
                   generatedAt=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    MANIFEST.write_text(json.dumps(package, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf8", newline="\n")
    HASHES.write_text(content, encoding="utf8", newline="\n")
    print(f"Updated {len(names)} skills ({FORMAT}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
