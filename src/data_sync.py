import subprocess
import sys
from pathlib import Path

REMOTE_BASE = "gdrive:Vanderholt-Magna-Data/HDPM"


def sync_data(direction: str = "pull", subdir: str = "processed") -> None:
    local_dir = Path("data") / subdir
    local_dir.mkdir(parents=True, exist_ok=True)
    remote_dir = f"{REMOTE_BASE}/{subdir}"

    src, dst = (remote_dir, str(local_dir)) if direction == "pull" else (str(local_dir), remote_dir)
    cmd = ["rclone", "copy", src, dst, "--progress"]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "pull"
    folder = sys.argv[2] if len(sys.argv) > 2 else "processed"
    sync_data(action, folder)
