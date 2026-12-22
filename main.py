"""The 3 a.m. mosquito introduces itself in one short line."""

import os

LINE = (
    "3 a.m., by your left ear in the bedroom: I came for the ankle, "
    "stayed for the drama."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # under 100 characters, over your ear


if __name__ == "__main__":
    main()
