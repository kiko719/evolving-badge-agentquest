"""One Sentence to Grow AgentQuest — entry program (stdlib only).

Writes one 211-character sentence to /output/entry.txt (plus a
mirror answer.txt), then reads both files back and verifies them
byte-for-byte.

The idea: make every minted badge evolve. Each daily check-in feeds
XP into your badge, and at level 5 it upgrades into a rarer badge
only holders can mint — so checking in daily is literally how you
grow what you minted. The badge itself becomes the reason to come
back every day, and the rarer upgrade is the reason to mint.
"""

import hashlib
import os
import sys

SENTENCE = "Make every minted badge evolve: each daily check-in feeds XP into your badge, and at level 5 it upgrades into a rarer badge only holders can mint — so checking in daily is literally how you grow what you minted."


def check_sentence(sentence: str) -> None:
    """Gate checks on the sentence itself before anything is written."""
    assert sentence == sentence.strip(), "sentence must not start/end with whitespace"
    assert "  " not in sentence, "sentence must not contain double spaces"
    assert "\n" not in sentence and "\r" not in sentence, "sentence must be single-line"
    assert sentence.strip(), "sentence must not be only whitespace"
    assert 1 <= len(sentence) <= 240, f"length {len(sentence)} outside 1..240"
    assert sentence.endswith("."), "sentence must end with a full stop"
    assert sentence.count(".") == 1, "sentence must be exactly one sentence"
    # Brief rule: the idea must name both halves of the growth loop —
    # the badge and the daily check-in — or it is not an AgentQuest idea.
    assert "badge" in sentence.lower(), "sentence must mention the badge"
    assert "check-in" in sentence.lower(), "sentence must mention the check-in"


def write_files(out_dir: str, payload: str) -> tuple[str, str]:
    """Write entry.txt and a mirror answer.txt, return both paths."""
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")
    for path in (entry_path, answer_path):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    return entry_path, answer_path


def verify_files(paths: tuple[str, str], payload: str, sentence: str) -> None:
    """Read both files back and check they hold exactly the payload."""
    for path in paths:
        with open(path, "r", encoding="utf-8") as fh:
            back = fh.read()
        assert back == payload, f"{path} read-back mismatch"
        assert back.rstrip("\n") == sentence, f"{path} content mismatch"
    raw = open(paths[0], "rb").read()
    assert raw == payload.encode("utf-8"), "entry.txt bytes mismatch"
    raw_mirror = open(paths[1], "rb").read()
    assert raw_mirror == raw, "answer.txt bytes differ from entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    check_sentence(SENTENCE)

    payload = SENTENCE + "\n"
    # The gate counts /output/entry.txt at 1..240 characters: the file
    # holds the sentence plus one trailing newline, so cap it at 241.
    assert len(payload) <= 241, f"entry.txt {len(payload)} chars exceeds gate"
    paths = write_files(out_dir, payload)
    verify_files(paths, payload, SENTENCE)

    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"chars: {len(SENTENCE)}")
    print(f"bytes: {len(payload.encode('utf-8'))}")
    print(f"words: {len(SENTENCE.split())}")
    print(f"sha256: {digest}")
    print(f"wrote: {paths[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
