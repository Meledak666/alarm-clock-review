import os

REVIEW_LINE = "Five stars: at 5:30 it woke my wife, kids, dog and both neighbors; the only one still asleep is me, who paid $49 for it."


def emit_alarm_review():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW_LINE + "\n")


if __name__ == "__main__":
    emit_alarm_review()
