"""Run one issue at a time. Progress and backups stay on this machine."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zlib

ROOT = Path(__file__).resolve().parent
STATE = ROOT / ".lab"
TASKS = json.loads((ROOT / "catalog.json").read_text(encoding="utf8"))
STARTERS = json.loads(zlib.decompress(base64.b64decode((ROOT / "lab/starters.dat").read_bytes())))


def folder(key):
    return ROOT / TASKS[key]["folder"]


def digest(key):
    result = hashlib.sha256()
    for name in sorted([*STARTERS[key], "test_api.py"]):
        path = folder(key) / name
        result.update(path.read_bytes() if path.is_file() else b"<missing>")
        result.update(b"\0")
    return result.hexdigest()


def history(key):
    return STATE / f"{key}.json"


def status(key):
    if not history(key).exists():
        return "TODO"
    record = json.loads(history(key).read_text())
    return record["result"] if record["digest"] == digest(key) else "EDITED"


def run(key, verbose):
    task = TASKS[key]
    print(f"\n[{key}] {task['title']}  |  {task['folder']}/README.md", flush=True)
    before = digest(key)
    args = [sys.executable, "-m", "pytest", task["folder"] + "/test_api.py"]
    args.extend(["-vv", "--tb=long"] if verbose else ["-q", "--tb=short"])
    code = subprocess.run(args, cwd=ROOT).returncode
    result = {0: "PASSED", 1: "FAILED"}.get(code, "ERROR")
    STATE.mkdir(exist_ok=True)
    history(key).write_text(json.dumps({"digest": before, "result": result}))
    return code


def reset(key):
    parent = STATE / "backups"
    parent.mkdir(parents=True, exist_ok=True)
    backup = Path(tempfile.mkdtemp(prefix=key + "-", dir=parent))
    for name in STARTERS[key]:
        path = folder(key) / name
        if path.is_symlink():
            raise SystemExit(f"Refusing to reset symlink {path}")
        if path.exists():
            shutil.copy2(path, backup / name)
    print("Backup:", backup)
    for name, text in STARTERS[key].items():
        path = folder(key) / name
        temp = backup / (name + ".new")
        temp.write_text(text, encoding="utf8", newline="\n")
        os.replace(temp, path)
    history(key).unlink(missing_ok=True)
    print("Restored", TASKS[key]["folder"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="list", help="1..32, A/B/C, list, progress, module, reset")
    parser.add_argument("target", nargs="?")
    parser.add_argument("-v", "--verbose", action="store_true", help="full pytest tracebacks")
    args = parser.parse_args()
    if args.target and args.action not in ("module", "reset"):
        parser.error("Unexpected second argument")
    if args.action in ("list", "progress"):
        states = {key: status(key) for key in TASKS}
        if args.action == "list":
            for key, task in TASKS.items():
                print(f"{key}  M{task['module']}  {states[key]:7}  {task['level']:6}  {task['title']}")
        for label, keys in [("Drills", list(TASKS)[:32]), ("Mocks", list(TASKS)[32:])]:
            done = sum(states[k] == "PASSED" for k in keys)
            print(f"{label}: {done}/{len(keys)} passed")
        return 0
    if args.action == "module":
        keys = [k for k, v in TASKS.items() if str(v["module"]) == args.target]
        if not keys:
            parser.error("Choose a module from 1 to 8")
        codes = [run(k, args.verbose) for k in keys]
        print(f"Module {args.target}: {codes.count(0)}/{len(keys)} passed")
        return max(codes)
    key = (args.target or args.action).upper()
    if key.isdecimal():
        key = key.zfill(2)
    if key not in TASKS:
        parser.error("Choose 1..32 or A/B/C")
    if args.action == "reset":
        reset(key)
        return 0
    return run(key, args.verbose)


if __name__ == "__main__":
    sys.exit(main())
