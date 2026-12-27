"""One-liner about typing dots that vanish."""
import os

TEXT = (
    "Three dots, then nothing — so I reheated my tea twice and rehearsed "
    "'no worries!' like it wasn't the third time this week."
)


def validate(text):
    assert 0 < len(text) <= 140, len(text)
    assert "\n" not in text
    lowered = text.lower()
    for keyword in ("three dots", "nothing", "tea", "no worries"):
        assert keyword in lowered, keyword


def main():
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
