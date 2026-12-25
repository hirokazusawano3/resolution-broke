import os

ENTRY = "I resolved to read one book a month and by January 3 I had bought 4, opened 1, and used it to level the wobbly table — the table, at least, is well-read."


# Construction notes (resolution-broke):
# - Candidates drafted (5): the ex's-profile midnight technicality;
#   eating over the sink at 2 a.m.; the book that levelled the table;
#   swearing at the fireworks at 12:01; and the 'Impulse Control' book
#   bought at 3 a.m. with express delivery. Pairwise: the
#   express-delivery line is a clean irony premise, but the table line
#   is a witnessed micro-event with a 4-to-1 cascade (bought 4, opened
#   1, levelled a table) and the only true hinge — "well-read" means
#   the book's contents until the last two words hand the quality to
#   the table. The sink line buries its punch mid-line.
# - Hinge: "well-read"; the funniest word is last, and the confession
#   (how the resolution broke) is the whole middle rather than an
#   added explanation. Format re-audit: one line, one sentence,
#   153/160 chars (machine-counted).
MAX_CHARS = 160


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    enders = sum(text.count(mark) for mark in ".!?")
    assert enders == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert "well-read" in text, "the hinge word must survive edits"
    assert "January 3" in text, "the witnessed date must survive edits"
    assert "wobbly table" in text, "the wobbly table must be present"
    assert text.count("table") == 2, "the table must be mentioned twice"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
