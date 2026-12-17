"""Scaffold a new video folder.

Usage: python3 tools/new_video.py <channel> <NN-slug> [outputs]
  channel  folder under channels/, e.g. american-property-report
  NN-slug  e.g. 03-wait-for-rates
  outputs  comma list of HyperFrames projects to create (default: long,short,thumb-a,thumb-b,thumb-short)

Creates channels/<channel>/videos/<NN-slug>/ with script.json, one project folder
per output (config copied from tools/templates/project) and an empty exports/.
"""
import json, pathlib, shutil, sys
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "tools/templates/project"


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    channel, slug = sys.argv[1], sys.argv[2]
    outputs = (sys.argv[3] if len(sys.argv) > 3 else "long,short,thumb-a,thumb-b,thumb-short").split(",")
    base = ROOT / "channels" / channel / "videos" / slug
    if base.exists():
        sys.exit(f"{base} already exists")
    (base / "exports").mkdir(parents=True)
    for out in outputs:
        d = base / out
        (d / "assets").mkdir(parents=True)
        shutil.copy(TEMPLATE / "hyperframes.json", d / "hyperframes.json")
        name = f"{slug}-{out}"
        pkg = json.loads((TEMPLATE / "package.json").read_text())
        pkg["name"] = name
        (d / "package.json").write_text(json.dumps(pkg, indent=2) + "\n")
        (d / "meta.json").write_text(json.dumps({"id": name, "name": name,
                                                  "createdAt": datetime.now(timezone.utc).isoformat()}, indent=2) + "\n")
    script = {"long": [{"id": "hook", "text": "TODO: the hook, with the most surprising number."}],
              "short": [{"id": "s1", "text": "TODO"}]}
    (base / "script.json").write_text(json.dumps(script, indent=1) + "\n")
    print("created", base.relative_to(ROOT))
    for p in sorted(base.iterdir()):
        print("  ", p.name)


if __name__ == "__main__":
    main()
