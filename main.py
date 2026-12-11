import hashlib
import os

LINE = (
    "Restart in 10 minutes. Yes, mid-screen-share with your boss watching. "
    "Yes, the Q4 deck is unsaved. No, 'Remind me later' was decorative "
    "\u2014 this update moves one icon."
)
EXPECTED_SHA256 = "a624d8a77d14c44eeb575fe37cc3185671254f5e2e7949970118b0ba5c4cb0b7"
EXPECTED_BYTES = 167


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
