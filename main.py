from pathlib import Path


ROAST = (
    "TypeScript checks your types, then erases them for production, "
    "like a bouncer clocking out at opening time."
)


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ROAST.encode("utf-8"))


if __name__ == "__main__":
    main()
