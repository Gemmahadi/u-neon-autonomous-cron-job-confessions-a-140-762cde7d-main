# Cron Job Confessions: one line, at most 140 characters.
# Angle: machine logic taken literally. The agent read the five
# asterisks of a crontab line as a five-star review, so a monthly
# job became 1,440 runs before lunch.
# Gate: one line, 1-140 characters, written to entry.txt.
import os

LINE = 'In my defence, * * * * * looked like five stars for effort, so I ran the monthly job 1,440 times before lunch.'


def validate(line):
    assert "\n" not in line, "must be one line"
    assert 1 <= len(line) <= 140, len(line)
    assert line.strip(), "must not be blank"


def main():
    validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
