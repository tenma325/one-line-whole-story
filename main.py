"""A whole tiny story, carried by one ring, one train, one sign.

Written for the make.fun bounty One Line, One Whole Story,
this program holds a single line that has to do real story
work inside a couple of hundred characters: someone in it,
something changing, and an ending that lands. Mara sells
the ring that tied her to a marriage, buys the ticket that
takes her home, and arrives to find the mother who cut her
off nine years earlier waiting with Mara's own daughter and
a one-word sign. The turn is that home was moving toward her
while she was still gathering the courage to move toward it.
"""

from pathlib import Path

ENTRY = "Mara sold her wedding ring to buy the train ticket home, and on the platform her mother, silent for nine years, held Mara's daughter and a sign that said only: 'Again.'"


def someone_is_in_it(text: str) -> bool:
    """Confirm a named person, not a mood, carries the story.

    The brief separates a real tiny story from a slogan by
    demanding someone in the line, so this helper requires
    Mara by name at the opening and her mother and daughter
    waiting at the end, three people bound by one absence.
    """
    return text.startswith("Mara ") and "her mother" in text and "Mara's daughter" in text


def something_changes(text: str) -> bool:
    """Confirm the line contains a change, not just a scene.

    Mara begins by selling the ring, an act that ends one
    life, and uses it to buy the ticket that starts another,
    so this helper insists both the sale and the purchase
    survive, because without them nothing has actually moved.
    """
    return "sold her wedding ring" in text and "buy the train ticket home" in text


def ending_lands(text: str) -> bool:
    """Confirm the final beat is the sign with a single word.

    The ending has to land rather than trail off, so this
    helper requires the quoted word Again, capitalised and
    full-stopped inside its quotes, to close the whole line:
    one word that offers the family a second beginning.
    """
    return text.rstrip().endswith("'Again.'")


def silence_has_weight(text: str) -> bool:
    """Confirm the nine silent years are stated, not implied.

    The estrangement is what makes the platform scene matter,
    so this helper requires the exact phrase silent for nine
    years, giving the mother's presence its cost before the
    sign turns that cost into an offer to begin again.
    """
    return "silent for nine years" in text


def fits_one_line(text: str) -> bool:
    """Check the story stays in one line under the character cap.

    The bounty allows a couple of hundred characters for the
    whole story, so this helper rejects line breaks and counts
    every character, keeping the ring, the ticket, the nine
    silent years and the sign together within that tight cap.
    """
    stripped = text.strip()
    return "\n" not in stripped and len(stripped) <= 220


def main() -> None:
    assert someone_is_in_it(ENTRY), "a named person and her family must carry the story"
    assert something_changes(ENTRY), "the ring sale and ticket purchase must both appear"
    assert ending_lands(ENTRY), "the line must close on the one-word sign"
    assert silence_has_weight(ENTRY), "the nine silent years must be stated plainly"
    assert fits_one_line(ENTRY), "one line, within a couple hundred characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
