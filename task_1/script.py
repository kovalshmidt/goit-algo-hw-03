
import shutil
import sys
from pathlib import Path


def copy(source: Path, destination: Path):
    # create destination if missing
    destination.mkdir(parents=True, exist_ok=True)

    for item in source.iterdir():
        if item.is_file():
            print(f"File: {item} in {source}")
            sub = destination / item.suffix
            sub.mkdir(exist_ok=True)
            shutil.copy2(item, sub / item.name)
            print(f"Copied to: {sub}")

        elif item.is_dir():
            print(f"Directory: {item} in {source}")
            copy(item, destination)


def main():
    args = sys.argv[1:]

    if len(args) == 0:
        raise ValueError("Missing source directory")

    source = Path(args[0])
    if not source.exists():
        raise ValueError(f"Source directory doesn't exist: {source}")

    if len(args) == 1:
        destination = Path("dist")
    else:
        destination = Path(args[1])

    copy(source, destination)


if __name__ == "__main__":
    main()
