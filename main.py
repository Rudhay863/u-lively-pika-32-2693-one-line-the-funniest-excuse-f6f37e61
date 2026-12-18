"""Write the LateAgain App Store description to /output/entry.txt."""
import os

ENTRY = """LateAgain turns a panicked morning into one polished excuse your boss can actually believe. Pick your boss type, then slide Believability from 'traffic' to 'my cat filed a restraining order against my alarm.' Lines match live traffic and weather: 'Sorry I'm late — my GPS rerouted me through a parade, a protest, and my own bad decisions.'
• Boss tones: strict, chill, HR-safe
• Never-repeat history
• One-tap copy or send
Download LateAgain — arrive late, but legendary."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
