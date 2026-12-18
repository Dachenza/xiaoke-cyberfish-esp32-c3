#!/usr/bin/env python3
"""Build and identify an application BIN for one exact XiaoKe board."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from app_contract import check_config, load_base_profile
from sdk import verify_sdk

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board")
    parser.add_argument("--build-dir", type=Path)
    parser.add_argument("--out", type=Path, help="Directory for the board's installation package")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,63}", args.board):
        parser.error("Invalid board code")
    try:
        profile = load_base_profile(ROOT, args.board)
    except (OSError, KeyError, ValueError) as error:
        parser.error(str(error))
    sdk = os.environ.get("IDF_PATH")
    if not sdk:
        parser.error("Activate the pinned ESP-IDF SDK first")
    verify_sdk(Path(sdk))
    output = args.build_dir.resolve() if args.build_dir else ROOT / "build/idf-6.1" / args.board
    cmake = shutil.which("cmake")
    ninja = shutil.which("ninja")
    if not cmake or not ninja:
        parser.error("Activate the pinned ESP-IDF SDK tools first")
    configure = [
        cmake, "-G", "Ninja", "-B", str(output),
        "-DPYTHON_DEPS_CHECKED=1", "-DPYTHON=" + Path(sys.executable).as_posix(),
        "-DESP_PLATFORM=1", "-DIDF_TARGET=" + profile["target"],
        "-DXIAOKE_BOARD=" + args.board,
        "-DXIAOKE_FLASH_MB=" + str(profile["flash_mb"]),
    ]
    build_environment = {
        **os.environ,
        "IDF_COMPONENT_MANAGER": "0",
        "PYTHONUTF8": "1",
        "PYTHONIOENCODING": "utf-8",
    }
    if os.name == "nt":
        # ccache can reuse setup.html.S for the generated places.bin.S object.
        build_environment["CCACHE_DISABLE"] = "1"
    subprocess.run([*configure, str(ROOT)], cwd=ROOT, env=build_environment, check=True)
    check_config(output / "sdkconfig", profile)
    subprocess.run([cmake, "--build", str(output)], cwd=ROOT, env=build_environment, check=True)
    package = args.out.resolve() if args.out else ROOT / "dist" / args.board
    subprocess.run([sys.executable, str(ROOT / "scripts/package.py"), "--build", str(output),
                    "--out", str(package), "--board", args.board], env=build_environment, check=True)


if __name__ == "__main__":
    main()
