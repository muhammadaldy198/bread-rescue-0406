from pathlib import Path

# Exactly three steps: separate without stirring, bread pulls
# the burnt smell, fork-fluff keeps the texture (no water).
TEXT = (
    "1. Off the heat, don't stir: lift only the pale top layer "
    "into a clean bowl, leaving every dark grain behind. "
    "2. Lay a slice of white bread on the saved rice, cover "
    "5 minutes to pull the burnt smell, then discard it. "
    "3. Fluff with a fork, never water, and serve."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError("text must be 1 to 280 characters")
    if TEXT.count("1. ") != 1 or TEXT.count("2. ") != 1:
        raise ValueError("exactly three numbered steps")
    if TEXT.count("3. ") != 1:
        raise ValueError("exactly three numbered steps")
    if "bread" not in TEXT:
        raise ValueError("the bread step absorbs the smell")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
