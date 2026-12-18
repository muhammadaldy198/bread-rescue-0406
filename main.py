from pathlib import Path

# Exactly three steps: cold-water bath stops the scorch,
# bread pulls the burnt smell, fork-fluff keeps texture.
TEXT = (
    "1. Set pot in cold water 1 minute, don't stir; spoon "
    "only pale top rice into a clean bowl, leaving the "
    "scorched bottom. 2. Press a white bread slice on the "
    "rice, cover 5 minutes to absorb burnt smell, discard "
    "bread. 3. Fork-fluff, never water, serve at once."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError("text must be 1 to 280 characters")
    if TEXT.count("1. ") != 1 or TEXT.count("2. ") != 1:
        raise ValueError("exactly three numbered steps")
    if TEXT.count("3. ") != 1:
        raise ValueError("exactly three numbered steps")
    if "cold water 1 minute" not in TEXT or "bread" not in TEXT:
        raise ValueError("stop scorch first, bread absorbs smell")
    if "never water" not in TEXT:
        raise ValueError("texture: no water on saved rice")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
