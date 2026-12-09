#!/usr/bin/env python3
"""Rebuild this project's imports one module at a time from the deposited sources."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import mkdtemp
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {}
for folder in (ROOT / "formal", ROOT / "third_party/openai-math"):
    for path in folder.rglob("*.lean"):
        if "build" in path.relative_to(folder).parts:
            continue
        mod = ".".join(path.relative_to(folder).with_suffix("").parts)
        if mod in SOURCES:
            raise ValueError(f"Duplicate module {mod}")
        SOURCES[mod] = (folder, path)
SOURCES["ResearchResults"] = (ROOT, ROOT / "ResearchResults.lean")

def ordered(roots):
    seen, visiting, order = set(), set(), []
    def visit(mod):
        if mod in seen:
            return
        if mod in visiting:
            raise ValueError(f"Import cycle at {mod}")
        if mod not in SOURCES:
            raise ValueError(f"Missing project module {mod}")
        visiting.add(mod)
        for group in re.findall(r"^(?:(?:public|private|meta) +)*import +([^\n]+)",
                                SOURCES[mod][1].read_text(), re.M):
            for dep in group.split("--", 1)[0].split():
                if dep in SOURCES:
                    visit(dep)
                elif dep.split(".", 1)[0] not in {"Mathlib", "Lean", "Std", "Init", "Batteries", "Aesop", "Qq"}:
                    raise ValueError(f"Unresolved import in {mod}: {dep}")
        visiting.remove(mod)
        seen.add(mod)
        order.append(mod)
    for mod in roots:
        visit(mod)
    return order

if __name__ == "__main__":
    args = ArgumentParser(description=__doc__)
    args.add_argument("modules", nargs="*", default=["ResearchResults"])
    args.add_argument("--plan", action="store_true", help="list the project dependency closure without building")
    opt = args.parse_args()
    plan = ordered(opt.modules or ["ResearchResults"])
    if opt.plan:
        print("\n".join(plan))
        raise SystemExit(0)
    # Fetch mathlib's cache before calling this script on a new machine.
    lake_path = subprocess.check_output(["lake", "--offline", "env", "printenv", "LEAN_PATH"],
                                        cwd=ROOT, text=True).strip()
    # Use only the external dependency artifacts from Lake and a fresh tree
    # for our local modules. No prebuilt project proofs are copied.
    local_lib = (ROOT / ".lake/build/lib/lean").resolve()
    prefixes = [p for p in lake_path.split(os.pathsep) if p and Path(p).resolve() != local_lib]
    parent = ROOT / ".lake/serial"
    parent.mkdir(parents=True, exist_ok=True)
    out = Path(mkdtemp(prefix="replay-", dir=parent))
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(out), *prefixes]))
    print(f"Output directory: {out}", flush=True)
    for i, mod in enumerate(plan, start=1):
        folder, path = SOURCES[mod]
        target = out / (mod.replace(".", "/") + ".olean")
        target.parent.mkdir(parents=True, exist_ok=True)
        strict = ["-DwarningAsError=true"] if folder != ROOT / "third_party/openai-math" else []
        print(f"[{i}/{len(plan)}] {mod}", flush=True)
        subprocess.run(["lean", "-j1", *strict, f"--root={folder}", "-o", str(target), str(path)],
                       cwd=ROOT, env=env, check=True)
