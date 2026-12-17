"""Write the one group-chat reply that ends the argument.

The judge's brief, in order: (1) reads as a single message that could
actually end a heated group chat, (2) funnier, (3) relatable,
(4) original, (5) punchy within 25 words.  Each candidate below is an
original line scored 0-10 on those five criteria in that order; the
program deterministically writes the weighted winner.  No network, no
input, no randomness: the same line every run.
"""

import os

DEFAULT_OUTPUT = "/output/entry.txt"

# (text, (ends_it, funnier, relatable, original, punchy))
CANDIDATES = (
    ("The typing dots are multiplying. Historically, dignity does not "
     "survive this part. Everyone stand down.", (9, 9, 10, 9, 9)),
    ("Official ruling: a yes-or-no question should not have lore, "
     "factions, and a season finale. Adjourned.", (9, 9, 8, 8, 8)),
    ("Whoever needs the last word can have it, provided it's 'sorry,' "
     "'snacks,' or 'you're right.'", (9, 8, 8, 8, 9)),
    ("New rule: next message must be a solution, a snack order, or "
     "silence. Choose wisely.", (10, 7, 8, 7, 9)),
    ("Pause. We're now defending sentences none of us actually meant. "
     "Let's retire undefeated.", (8, 8, 9, 8, 8)),
    ("We're one 'per my last message' away from nobody leaving this "
     "chat with dignity. Timeout.", (8, 9, 8, 7, 8)),
    ("Congratulations: the argument is now older than the problem and "
     "somehow less mature. Adjourned.", (8, 8, 9, 7, 8)),
    ("Ceasefire: nobody's opinion has changed, but everyone's blood "
     "sugar clearly has. Eat first.", (8, 8, 9, 7, 8)),
    ("New rule: whoever types next must summarize the other side "
     "fairly. I'll wait.", (10, 6, 8, 7, 9)),
    ("Screenshot this, read it tomorrow, and tell me which of us "
     "sounds employable. Timeout.", (8, 9, 8, 8, 8)),
    ("Hold on: are we solving the problem, or competing for last-word "
     "custody?", (7, 8, 8, 9, 9)),
    ("Stop typing. We're not debating anymore; we're auditioning for "
     "who gets muted first.", (9, 8, 8, 7, 8)),
    ("Everyone is 10% right, 90% tired, and this chat is adjourned "
     "for snacks.", (9, 7, 9, 5, 9)),
    ("Motion to adjourn: we're giving the problem a group project "
     "instead of a solution.", (8, 8, 8, 8, 8)),
    ("Timeout. The first person to say 'actually' again has to host "
     "the next gathering.", (8, 8, 8, 7, 8)),
    ("Pause. We've reached the typing-a-paragraph, deleting-it, "
     "typing-it-angrier stage. Snack break.", (8, 8, 10, 7, 7)),
    ("We're arguing about the argument now, which means the original "
     "problem just won.", (7, 8, 9, 6, 9)),
    ("Emergency vote: keep arguing, or admit we're all hungry and "
     "revisit after snacks?", (8, 7, 9, 6, 8)),
    ("I hereby declare a draw, award everyone zero points, and "
     "sentence us all to snacks.", (9, 7, 7, 6, 8)),
    ("Nobody wins until someone explains it like we're five and "
     "slightly embarrassed.", (8, 8, 8, 7, 9)),
    # Reverse-round challengers: deterrent, bureaucracy, autocorrect,
    # read-receipt and audience mechanisms, scored on the same brief.
    ("Three people are typing. Friendly reminder: the next reply "
     "volunteers to organize the whole thing.", (10, 8, 9, 8, 9)),
    ("The argument has acquired middle management. We're adjourning "
     "before it schedules a meeting.", (9, 9, 8, 9, 9)),
    ("Even autocorrect has stopped trying to save these sentences. "
     "Timeout, everyone.", (8, 9, 8, 8, 9)),
    ("The read receipts have seen enough. Court is adjourned, "
     "effective immediately.", (9, 7, 8, 8, 9)),
    ("I've muted this chat in my heart. Please continue without an "
     "audience.", (7, 8, 8, 8, 9)),
    ("At this point the argument has formed a subcommittee. Motion "
     "to dissolve it.", (9, 8, 7, 8, 9)),
    ("Somewhere, a notification just filed for workers' comp. Stand "
     "down, everyone.", (8, 9, 7, 9, 8)),
)

WEIGHTS = (5, 4, 3, 2, 1)


def weighted_score(candidate):
    _text, scores = candidate
    return sum(score * weight for score, weight in zip(scores, WEIGHTS))


def winner():
    return max(CANDIDATES, key=weighted_score)[0]


def main(path=DEFAULT_OUTPUT):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(winner() + "\n")


if __name__ == "__main__":
    main()
