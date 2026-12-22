"""List or delete old backup files, keeping the newest ones."""

import argparse
import pathlib
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=pathlib.Path)
    parser.add_argument("--keep", type=int, default=7, help="how many files to keep")
    parser.add_argument("--delete", action="store_true", help="really delete the files")
    args = parser.parse_args()

    if not args.folder.is_dir():
        print(f"No such folder: {args.folder}", file=sys.stderr)
        return 2
    if args.keep < 1:
        print("--keep must be at least 1", file=sys.stderr)
        return 2

    backups = [p for p in args.folder.glob("*.zip") if p.is_file()]
    backups.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    for path in backups[args.keep:]:
        if args.delete:
            path.unlink()
        print(("deleted " if args.delete else "would delete ") + path.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
