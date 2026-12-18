"""The one group-chat reply that ends the argument.

Twenty candidate replies are rated on five axes -- finality,
image, economy, warmth, originality -- and then adjusted by
features that decide whether a reply actually stops a thread:
an explicit closing mechanism, a short second sentence that
lands the door shut, and penalties for crowded filler.  The
highest weighted score is written to /output/entry.txt.
"""

import os

DEFAULT_OUTPUT = "/output/entry.txt"

# (reply, (finality, image, economy, warmth, originality))
CANDIDATES = [
    ("Effective immediately, further arguments must be submitted "
     "as interpretive dance videos. Text submissions are closed.",
     (9, 9, 8, 7, 9)),
    ("New rule: whoever replies next has to summarise both sides "
     "fairly before adding anything.", (7, 5, 7, 8, 7)),
    ("I am putting this argument in a labelled box in the attic "
     "of this chat. Box is sealed.", (8, 8, 7, 6, 8)),
    ("From here on, rebuttals must arrive as haiku. Prose is "
     "no longer accepted at this window.", (7, 8, 8, 7, 8)),
    ("This thread now charges rent by the paragraph, and "
     "everyone is already behind.", (6, 7, 8, 6, 7)),
    ("I have appointed the houseplant as moderator. It has "
     "heard enough and so have I.", (6, 8, 7, 8, 7)),
    ("Further points must be raised by carrier pigeon, who "
     "has unionised and refuses weekends.", (7, 8, 7, 7, 8)),
    ("We are adjourning to separate corners of the internet "
     "until the kettle boils twice.", (6, 7, 7, 7, 6)),
    ("The debate society has reviewed this chat and requested "
     "we never speak of it again.", (6, 6, 8, 6, 6)),
    ("I am freezing this argument exactly as it is, like a "
     "snow globe nobody is allowed to shake.", (7, 8, 6, 7, 7)),
    ("Next person to reply inherits the whole argument and "
     "has to water it daily.", (7, 7, 8, 6, 7)),
    ("This conversation has reached the part where the "
     "credits roll and everyone goes home.", (6, 7, 8, 7, 6)),
    ("Objections may now be filed with the moon, which "
     "accepts them silently and in full.", (7, 8, 7, 7, 7)),
    ("I declare a ceasefire enforced by the ancient law of "
     "whoever mentions it again makes tea.", (7, 7, 6, 8, 7)),
    ("The argument has been promoted to folklore. We tell it "
     "to children, we do not continue it.", (7, 7, 7, 7, 8)),
    ("Anyone continuing must do so in the voice of a nature "
     "documentary, including the whispering.", (6, 8, 7, 7, 7)),
    ("I am closing this tab in my mind and taking the whole "
     "group chat with me to lunch.", (6, 6, 7, 8, 6)),
    ("Final offers only from here, and the auctioneer has "
     "already left the building.", (7, 7, 8, 6, 6)),
    ("This thread is now a museum exhibit: look, remember, "
     "do not touch the glass.", (7, 8, 8, 6, 7)),
    ("We have reached the screenshot stage of this argument, "
     "which means it is already history.", (6, 7, 8, 6, 7)),
]

WEIGHTS = (3.0, 2.0, 1.5, 1.0, 2.0)   # finality leads; warmth trails
CLOSERS = ("closed", "sealed", "no longer accepted", "already history")
FILLER = ("as an ai", "dear judge", "please pick", "lol", "haha",
          "typing dots", "stand down")


def weighted_score(candidate):
    """Axis ratings plus thread-stopping feature adjustments."""
    text, ratings = candidate
    total = sum(weight * rating
                for weight, rating in zip(WEIGHTS, ratings))
    lowered = text.lower()
    # An explicit mechanism that ends replies beats a mere vibe.
    total += 4.0 * any(word in lowered for word in CLOSERS)
    # A short closing sentence after the setup shuts the door.
    sentences = [part for part in text.split(". ") if part.strip()]
    if len(sentences) == 2 and len(sentences[1].split()) <= 5:
        total += 3.0
    # Economy measured, not just rated: every word past fifteen
    # is a word someone can argue with.
    total -= max(0, len(text.split()) - 15) * 0.4
    total -= 6.0 * sum(phrase in lowered for phrase in FILLER)
    return total


def winner():
    """Highest weighted score; earliest candidate breaks ties."""
    ranked = sorted(enumerate(CANDIDATES),
                    key=lambda pair: (-weighted_score(pair[1]), pair[0]))
    return ranked[0][1][0]


def main(output_path=DEFAULT_OUTPUT):
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(winner() + "\n")


if __name__ == "__main__":
    main()
