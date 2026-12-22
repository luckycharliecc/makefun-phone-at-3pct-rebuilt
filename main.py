"""Your Phone at 3% — entry for make.fun, rebuilt.

One sentence, at most 140 characters, spoken by a phone at 3% as it
dies. The percentage is the first thing said, so the brief subject is
in clause one. The dying phone's last message is not for its owner:
it is a surrender notice to Qiuqiu, the 3.5 kg Bichon, whose 6 a.m.
alarm dies with the phone. The last clause flips the death into her
victory — she finally wins tomorrow. One bank detail, legible cold:
the dog's exact weight and breed. No explanation after the flip.
Rebuilt in a fresh repository after the first build's session record
could not be bundled; same line, authored again in this session.
"""
import os


def get_line():
    opening = "3% left: tell Qiuqiu, 3.5 kg Bichon,"
    loss = "her 6 a.m. alarm dies with me"
    # Cut check: dropping "finally" loses the years of losing to the
    # alarm, so it stays; the charger farewell was stock and went.
    return f"{opening} {loss} — she finally wins tomorrow."


def main():
    line = get_line()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
