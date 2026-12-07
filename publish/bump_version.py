"""Update the root VERSION file from the version argument passed by semantic-release."""

from pathlib import Path
import sys


def main() -> int:
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("Usage: python publish/bump_version.py <version>", file=sys.stderr)
        return 1

    new_version = sys.argv[1].strip()
    version_file = Path(__file__).resolve().parent.parent / "VERSION"
    version_file.write_text(f"{new_version}\n", encoding="utf-8")
    print(f"Updated {version_file.name} to {new_version}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
