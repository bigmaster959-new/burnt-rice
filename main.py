"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt.
The gate allows 1 to 280 characters, so the text is kept tight:
stop the cooking, lift only the pale top layer, then let plain
bread absorb the smoky smell before fluffing.
"""

import os

# Each step earns its place: resting stops more scorching and
# keeps char out of the spoon's path, lifting only the pale layer
# saves the most rice without crushing it, and the bread cover
# drinks up the smoky smell with no extra water to sog the grains.
ENTRY = (
    "1. Off the heat, lid on, don't stir for 2 minutes; "
    "steam loosens the good rice. "
    "2. Spoon only the pale top layer into a bowl, "
    "stopping above the crust, dark bits left behind. "
    "3. Lay bread on top, cover 5 minutes to absorb "
    "the smoke smell, remove it, fluff gently with a fork."
)


def check(text: str) -> str:
    """Guard the gate locally: three numbered steps, 1-280 chars.

    No water is added anywhere in the rescue, so the saved grains
    stay fluffy and separate instead of turning mushy; the bread,
    not a rinse, is what pulls the burnt smell out.
    """
    assert 1 <= len(text) <= 280, len(text)
    for marker in ("1. ", "2. ", "3. "):
        assert marker in text, marker
    assert "4. " not in text
    return text


def main() -> None:
    text = check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
