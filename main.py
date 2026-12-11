# Last words of a laptop at 1% battery.
import sys

FAREWELL_PARTS = [
    "Tell my charger I loved her.",
    "And delete the browser history — especially the 3 a.m. tabs.",
]


class DyingLaptop:
    """Panicked, dramatic, and out of battery."""

    def __init__(self, parts):
        self.parts = parts

    def speak(self):
        return " ".join(self.parts)


if __name__ == "__main__":
    line = DyingLaptop(FAREWELL_PARTS).speak()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError as err:
        print(f"could not write entry: {err}", file=sys.stderr)
        raise
