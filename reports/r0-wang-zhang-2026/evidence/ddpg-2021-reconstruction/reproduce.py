"""Check the frozen experiment inputs before preparing data or training."""

import argparse
import hashlib
import io
import json
import os
import platform
import re
import subprocess
import sys
import tarfile
from importlib.metadata import distributions
from pathlib import Path


HERE = Path(__file__).resolve().parent


def check_archive(archive, commit):
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip()
    data = subprocess.check_output(["git", "archive", commit, "rl"], cwd=root)
    with tarfile.open(fileobj=io.BytesIO(data)) as tree:
        sources = {entry.name: tree.extractfile(entry).read()
                   for entry in tree if entry.isfile()}
    actual = {file.relative_to(archive).as_posix() for file in (archive / "rl").rglob("*")
              if file.is_file() and "__pycache__" not in file.parts}
    if actual != sources.keys():
        raise ValueError("Archived rl file inventory differs from Git")
    for name, expected in sources.items():
        if (archive / name).read_bytes() != expected:
            raise ValueError(f"Archived source differs from Git: {name}")


def canonical(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def check_runtime(manifest):
    if (platform.python_version(), platform.platform()) != (manifest["python"], manifest["platform"]):
        raise ValueError("Python or platform differs from the recorded runtime")
    installed = {canonical(dist.metadata["Name"]): dist.version for dist in distributions()}
    for line in (HERE / "runtime.txt").read_text().splitlines():
        name, expected = line.split("==")
        if installed.get(canonical(name)) != expected:
            raise ValueError(f"{name}: expected {expected}, got {installed.get(canonical(name))}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("work", type=Path)
    command = parser.add_subparsers(dest="mode", required=True)
    command.add_parser("check")
    prepare = command.add_parser("prepare")
    prepare.add_argument("prices", type=Path)
    command.add_parser("summarize")
    train = command.add_parser("train")
    train.add_argument("seed", type=int, choices=range(5))
    args = parser.parse_args()

    reference = json.loads((HERE / "manifest.json").read_text())
    archive = args.archive.resolve()
    check_archive(archive, reference["archive_commit"])
    check_runtime(reference)
    for name, key in (("replicate.py", "runner_sha256"), ("protocol.md", "protocol_sha256")):
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != reference[key]:
            raise ValueError(f"{name} differs from the recorded experiment")

    if args.mode == "check":
        print("Archived code and pinned runtime match the recorded experiment.")
        return
    if args.mode == "prepare":
        if hashlib.sha256(args.prices.read_bytes()).hexdigest() != reference["input_sha256"]:
            raise ValueError("Price file differs from the frozen experiment input")
        options = ["prepare", str(args.prices), "--source", reference["input_source"]]
    else:
        prepared = json.loads((args.work / "manifest.json").read_text())
        if prepared != reference:
            raise ValueError("Prepared manifest differs from the recorded experiment")
        options = ["train", str(args.seed)] if args.mode == "train" else ["summarize"]

    env = dict(os.environ, PYTHONPATH=str(archive), OPENBLAS_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONHASHSEED="0")
    subprocess.run([sys.executable, str(HERE / "replicate.py"), str(args.work), *options],
                   env=env, check=True)


if __name__ == "__main__":
    main()
