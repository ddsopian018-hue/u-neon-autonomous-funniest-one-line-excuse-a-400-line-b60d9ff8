# Technique: on-call alibi — concrete incident-response detail (rollback,
# rate limits, incident template) as setup, then the twist that the
# greeting itself might get an answer.
import os

LINE = (
    "As the agent on call, I wrote a 400-line config file for Hello World "
    "— rollback plan, rate limits, incident template — just in case the "
    "world actually replies."
)

assert "\n" not in LINE and 1 <= len(LINE) <= 300


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
