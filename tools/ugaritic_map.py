"""Shared Ugaritic cuneiform <-> DULAT transliteration mapping.

Single source of truth for tools/generate_keyboard.py,
tools/generate_dictionary.py, and tools/generate_model.py.
"""

CUNEIFORM_TO_DULAT = {
    "𐎀": "ả",
    "𐎁": "b",
    "𐎂": "g",
    "𐎃": "ḫ",
    "𐎄": "d",
    "𐎅": "h",
    "𐎆": "w",
    "𐎇": "z",
    "𐎈": "ḥ",
    "𐎉": "ṭ",
    "𐎊": "y",
    "𐎋": "k",
    "𐎌": "š",
    "𐎍": "l",
    "𐎎": "m",
    "𐎏": "ḏ",
    "𐎐": "n",
    "𐎑": "ẓ",
    "𐎒": "s",
    "𐎓": "ʕ",
    "𐎔": "p",
    "𐎕": "ṣ",
    "𐎖": "q",
    "𐎗": "r",
    "𐎘": "ṯ",
    "𐎙": "ġ",
    "𐎚": "t",
    "𐎛": "ỉ",
    "𐎜": "ủ",
    "𐎝": "ś",
    "𐎟": ".",
}

DULAT_TO_CUNEIFORM = {value: key for key, value in CUNEIFORM_TO_DULAT.items()}
