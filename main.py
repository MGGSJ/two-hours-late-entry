"""Two-hours-late entry: one excuse text fired off to the boss.

The brief caps the message below twenty-five words. The program
stores it in /output/entry.txt for the competition harness.
"""
import os

MESSAGE_PARTS = [
    "Sorry—my neighbor's parrot learned my alarm sound,",
    "snoozed me twice, then demanded breakfast.",
    "I'm leaving now, dignity pending.",
]


def compose() -> str:
    text = " ".join(MESSAGE_PARTS)
    words = text.split()
    assert len(words) < 25, f"excuse ran to {len(words)} words"
    assert "http" not in text
    assert text == text.strip()
    return text


def save(text: str) -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        destination = "/output/entry.txt"
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")


if __name__ == "__main__":
    save(compose())
