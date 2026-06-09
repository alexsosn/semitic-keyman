#!/usr/bin/env python3
"""Generate the Ugaritic transliteration Keyman keyboard source files."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
KEYBOARD_ID = "ugaritic_translit"
KEYBOARD_NAME = "Transliteration"
PACKAGE_NAME = "Ugaritic Transliteration Keyboard"
VERSION = "1.0.0"
FONT_STACK = 'Calibri, -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif'
FIXED_CUSTOM_IDS = {"\t": "U_E000"}


VOWEL_VARIANTS = {
    "a": ["ă", "ā", "ā\u0306", "â", "ǎ"],
    "e": ["ĕ", "ē", "ē\u0306", "ê", "ě"],
    "i": ["ĭ", "ī", "ī\u0306", "î", "ǐ"],
    "o": ["ŏ", "ō", "ō\u0306", "ô", "ǒ"],
    "u": ["ŭ", "ū", "ū\u0306", "û", "ǔ"],
    "v": ["v\u0357", "v\u0306", "v\u0304", "v\u0304\u0306", "v\u0302", "v\u030c", "ᵥ"],
    "A": ["Ă", "Ā", "Ā\u0306", "Â", "Ǎ"],
    "E": ["Ĕ", "Ē", "Ē\u0306", "Ê", "Ě"],
    "I": ["Ĭ", "Ī", "Ī\u0306", "Î", "Ǐ"],
    "O": ["Ŏ", "Ō", "Ō\u0306", "Ô", "Ǒ"],
    "U": ["Ŭ", "Ū", "Ū\u0306", "Û", "Ǔ"],
    "V": ["V\u0357", "V\u0306", "V\u0304", "V\u0304\u0306", "V\u0302", "V\u030c"],
}

NON_PUA_CUSTOM_IDS = {
    "v\u0357": "T_V_LOW_0357",
    "v\u0306": "T_V_LOW_0306",
    "v\u0304": "T_V_LOW_0304",
    "v\u0304\u0306": "T_V_LOW_0304_0306",
    "v\u0302": "T_V_LOW_0302",
    "v\u030c": "T_V_LOW_030C",
    "V\u0357": "T_V_CAP_0357",
    "V\u0306": "T_V_CAP_0306",
    "V\u0304": "T_V_CAP_0304",
    "V\u0304\u0306": "T_V_CAP_0304_0306",
    "V\u0302": "T_V_CAP_0302",
    "V\u030c": "T_V_CAP_030C",
}

CUNEIFORM_BY_TRANSLIT = {
    "ả": "𐎀",
    "b": "𐎁",
    "g": "𐎂",
    "ḫ": "𐎃",
    "d": "𐎄",
    "h": "𐎅",
    "w": "𐎆",
    "z": "𐎇",
    "ḥ": "𐎈",
    "ṭ": "𐎉",
    "y": "𐎊",
    "k": "𐎋",
    "š": "𐎌",
    "l": "𐎍",
    "m": "𐎎",
    "ḏ": "𐎏",
    "n": "𐎐",
    "ẓ": "𐎑",
    "s": "𐎒",
    "ʕ": "𐎓",
    "p": "𐎔",
    "ṣ": "𐎕",
    "q": "𐎖",
    "r": "𐎗",
    "ṯ": "𐎘",
    "ġ": "𐎙",
    "t": "𐎚",
    "ỉ": "𐎛",
    "ủ": "𐎜",
    "ś": "𐎝",
    ".": "𐎟",
}

CUNEIFORM_AFTER = {
    **CUNEIFORM_BY_TRANSLIT,
    "Ḫ": "𐎃",
    "Ḥ": "𐎈",
    "Ṭ": "𐎉",
    "Š": "𐎌",
    "Ḏ": "𐎏",
    "Ẓ": "𐎑",
    "Ṣ": "𐎕",
    "Ṯ": "𐎘",
    "Ġ": "𐎙",
    "Ś": "𐎝",
}


def with_cuneiform(options: list[str], *, base: str | None = None) -> list[str]:
    result = []
    if base is not None:
        result.append(CUNEIFORM_BY_TRANSLIT[base])
    for option in options:
        result.append(option)
        sign = CUNEIFORM_AFTER.get(option)
        if sign is not None:
            result.append(sign)
    return result


SPECIALS = [
    "ả",
    "ỉ",
    "ủ",
    "ə",
    "ᵥ",
    *[char for variants in VOWEL_VARIANTS.values() for char in variants],
    "√",
    "⟨",
    "⟩",
    "Ŧ",
    "ŧ",
    "Ž",
    "ž",
    "S\u0300",
    "s\u0300",
    "Ø",
    "ø",
    *CUNEIFORM_BY_TRANSLIT.values(),
    "ʔ",
    "ʕ",
    "ʾ",
    "ʿ",
    "ˀ",
    "ˁ",
    "Ð",
    "ð",
    "Ḏ",
    "ḏ",
    "Ġ",
    "ġ",
    "Ģ",
    "ģ",
    "Ḥ",
    "ḥ",
    "Ḫ",
    "ḫ",
    "Ś",
    "ś",
    "Ṣ",
    "ṣ",
    "Š",
    "š",
    "Ṭ",
    "ṭ",
    "Ṯ",
    "ṯ",
    "ө",
    "θ",
    "Ẓ",
    "ẓ",
    "\u0357",
    "\u0351",
    "\u0300",
    "\u0301",
    "\u0304",
    "\u0302",
    "\u030c",
    "\u0306",
    "\u030a",
    "\u0323",
    "\u0331",
    "\u032e",
    "⸢",
    "⸣",
    "b\u0331",
    "g\u0304",
    "k\u0331",
    "p\u0304",
    "B\u0331",
    "G\u0304",
    "K\u0331",
    "P\u0304",
]

MULTI_OUTPUTS = {
    *(char for variants in VOWEL_VARIANTS.values() for char in variants if len(char) > 1),
    "S\u0300",
    "s\u0300",
    "b\u0331",
    "g\u0304",
    "k\u0331",
    "p\u0304",
    "B\u0331",
    "G\u0304",
    "K\u0331",
    "P\u0304",
}

COMBINING_LABELS = {
    "\u0357": "◌͗",
    "\u0351": "◌͑",
    "\u0300": "◌̀",
    "\u0301": "◌́",
    "\u0304": "◌̄",
    "\u0302": "◌̂",
    "\u030c": "◌̌",
    "\u0306": "◌̆",
    "\u030a": "◌̊",
    "\u0323": "◌̣",
    "\u0331": "◌̱",
    "\u032e": "◌̮",
}

KEY_LABELS = {
    **COMBINING_LABELS,
    "\t": "Tab",
    "⸢": "⌜",
    "⸣": "⌝",
}

LONGPRESS = {
    "K_Q": with_cuneiform([], base="q"),
    "K_W": with_cuneiform([], base="w"),
    "K_A": with_cuneiform(["ả", *VOWEL_VARIANTS["a"]]),
    "K_E": ["ə", *VOWEL_VARIANTS["e"]],
    "K_R": with_cuneiform([], base="r"),
    "K_Y": with_cuneiform([], base="y"),
    "K_I": with_cuneiform(["ỉ", *VOWEL_VARIANTS["i"]]),
    "K_O": [*VOWEL_VARIANTS["o"]],
    "K_U": with_cuneiform(["ủ", *VOWEL_VARIANTS["u"]]),
    "K_V": [*VOWEL_VARIANTS["v"]],
    "K_B": with_cuneiform(["b\u0331"], base="b"),
    "K_D": with_cuneiform(["ḏ", "ð"], base="d"),
    "K_G": with_cuneiform(["ġ", "ģ", "g\u0304"], base="g"),
    "K_H": with_cuneiform(["ḥ", "ḫ"], base="h"),
    "K_K": with_cuneiform(["k\u0331"], base="k"),
    "K_L": with_cuneiform([], base="l"),
    "K_M": with_cuneiform([], base="m"),
    "K_N": with_cuneiform([], base="n"),
    "K_P": with_cuneiform(["p\u0304"], base="p"),
    "K_S": with_cuneiform(["ś", "ṣ", "š", "s\u0300"], base="s"),
    "K_T": with_cuneiform(["ṭ", "ṯ", "θ", "ө", "ŧ"], base="t"),
    "K_Z": with_cuneiform(["ẓ", "ž"], base="z"),
    "U_0294": ["ʾ", "ˀ", "'"],
    "U_0295": with_cuneiform(["ʿ", "ˁ", "`"], base="ʕ"),
    "U_002E": with_cuneiform([], base="."),
    "U_003C": ["⟨"],
    "U_003E": ["⟩"],
}

SHIFT_LONGPRESS = {
    "U_0041": ["𐎀", *VOWEL_VARIANTS["A"]],
    "U_0042": with_cuneiform(["B\u0331"], base="b"),
    "U_0045": [*VOWEL_VARIANTS["E"]],
    "U_0044": with_cuneiform(["Ḏ", "Ð"], base="d"),
    "U_0047": with_cuneiform(["Ġ", "Ģ", "G\u0304"], base="g"),
    "U_0048": with_cuneiform(["Ḥ", "Ḫ"], base="h"),
    "U_0049": ["𐎛", *VOWEL_VARIANTS["I"]],
    "U_004B": with_cuneiform(["K\u0331"], base="k"),
    "U_004C": with_cuneiform([], base="l"),
    "U_004D": with_cuneiform([], base="m"),
    "U_004E": with_cuneiform([], base="n"),
    "U_004F": [*VOWEL_VARIANTS["O"]],
    "U_0050": with_cuneiform(["P\u0304"], base="p"),
    "U_0051": with_cuneiform([], base="q"),
    "U_0052": with_cuneiform([], base="r"),
    "U_0053": with_cuneiform(["Ś", "Ṣ", "Š", "S\u0300"], base="s"),
    "U_0054": with_cuneiform(["Ṭ", "Ṯ", "Ŧ"], base="t"),
    "U_0055": ["𐎜", *VOWEL_VARIANTS["U"]],
    "U_0056": [*VOWEL_VARIANTS["V"]],
    "U_0057": with_cuneiform([], base="w"),
    "U_0059": with_cuneiform([], base="y"),
    "U_005A": with_cuneiform(["Ẓ", "Ž"], base="z"),
    "U_02BE": ["ʔ", "ˀ", "'"],
    "U_02BF": with_cuneiform(["ʕ", "ˁ", "`"]),
    "U_002E": with_cuneiform([], base="."),
    "U_003C": ["⟨"],
    "U_003E": ["⟩"],
}

PHONE_ROWS = [
    [("U_E000", "\t"), ("K_Q", "q"), ("K_W", "w"), ("K_E", "e"), ("K_R", "r"), ("K_T", "t"), ("K_Y", "y"), ("K_U", "u"), ("K_I", "i"), ("K_O", "o"), ("K_P", "p")],
    [("K_A", "a"), ("K_S", "s"), ("K_D", "d"), ("K_F", "f"), ("K_G", "g"), ("K_H", "h"), ("K_J", "j"), ("K_K", "k"), ("K_L", "l"), ("U_0294", "ʔ"), ("U_00F8", "ø")],
    [("K_Z", "z"), ("K_X", "x"), ("K_C", "c"), ("K_V", "v"), ("K_B", "b"), ("K_N", "n"), ("K_M", "m"), ("U_0295", "ʕ")],
]

SHIFT_ROWS = [
    [("U_E000", "\t"), ("K_Q", "Q"), ("K_W", "W"), ("K_E", "E"), ("K_R", "R"), ("K_T", "T"), ("K_Y", "Y"), ("K_U", "U"), ("K_I", "I"), ("K_O", "O"), ("K_P", "P")],
    [("K_A", "A"), ("K_S", "S"), ("K_D", "D"), ("K_F", "F"), ("K_G", "G"), ("K_H", "H"), ("K_J", "J"), ("K_K", "K"), ("K_L", "L"), ("U_02BE", "ʾ"), ("U_00D8", "Ø")],
    [("K_Z", "Z"), ("K_X", "X"), ("K_C", "C"), ("K_V", "V"), ("K_B", "B"), ("K_N", "N"), ("K_M", "M"), ("U_02BF", "ʿ")],
]

NUMERIC_ROWS = [
    list("1234567890"),
    [*list("@#$%&+-*/"), "√"],
    ["(", ")", "[", "]", "{", "}", "⸢", "⸣"],
    [".", ",", ":", ";", "!", "?", "=", "_", "<", ">"],
]

DIACRITIC_ROWS = [
    ["\u0357", "\u0351", "\u0300", "\u0301", "\u0304", "\u0302", "\u030c", "\u0306", "\u030a"],
    ["\u0323", "\u0331", "\u032e"],
]


def unicode_id(char: str) -> str:
    if len(char) != 1:
        raise ValueError(f"Expected a single code point, got {char!r}")
    return f"U_{ord(char):04X}"


def unicode_out(char: str) -> str:
    return f"U+{ord(char):04X}"


CUSTOM_OUTPUTS: dict[str, str] = {}
CUSTOM_IDS: dict[str, str] = {
    **FIXED_CUSTOM_IDS,
    **{
        text: f"U_{0xE100 + index:04X}"
        for index, text in enumerate(sorted(MULTI_OUTPUTS))
    },
    **NON_PUA_CUSTOM_IDS,
}


def custom_key_id(text: str) -> str:
    if text in CUSTOM_IDS:
        return CUSTOM_IDS[text]
    return "T_" + "_".join(f"{ord(ch):04X}" for ch in text)


def output_id(text: str) -> str:
    if text in CUSTOM_IDS:
        key_id = custom_key_id(text)
        CUSTOM_OUTPUTS[key_id] = text
        return key_id
    if len(text) == 1:
        return unicode_id(text)
    key_id = custom_key_id(text)
    CUSTOM_OUTPUTS[key_id] = text
    return key_id


def output_codepoints(text: str) -> str:
    return " ".join(unicode_out(ch) for ch in text)


def key_obj(
    key_id: str,
    text: str,
    *,
    hint: str | None = None,
    layer: str | None = None,
    width: int | None = None,
    sp: int | None = None,
    nextlayer: str | None = None,
    sk: list[str] | None = None,
) -> dict:
    obj: dict[str, object] = {"id": key_id, "text": text}
    if hint is not None:
        obj["hint"] = hint
    if layer is not None:
        obj["layer"] = layer
    if width is not None:
        obj["width"] = width
    if sp is not None:
        obj["sp"] = sp
    if nextlayer is not None:
        obj["nextlayer"] = nextlayer
    if sk:
        obj["sk"] = [{"text": KEY_LABELS.get(ch, ch), "id": output_id(ch)} for ch in sk]
    return obj


def char_key(char: str, *, width: int | None = None, layer: str | None = None) -> dict:
    return key_obj(output_id(char), KEY_LABELS.get(char, char), width=width, layer=layer)


def row(row_id: int, keys: list[dict]) -> dict:
    return {"id": row_id, "key": keys}


def spacer(layer_id: str, row_id: int) -> dict:
    return key_obj(f"T_{layer_id}_{row_id}_spacer", "", width=10, sp=10)


def base_layer(layer_id: str, rows: list[list[tuple[str, str]]], *, shifted: bool) -> dict:
    layout_rows = []
    for row_id, pairs in enumerate(rows, start=1):
        keys = []
        if row_id == 3:
            keys.append(key_obj("K_SHIFT", "*Shift*", sp=2 if shifted else 1, nextlayer="default" if shifted else "shift", width=120))
        for key_id, text in pairs:
            output_key_id = output_id(text) if shifted and len(text) == 1 and text.isalpha() else key_id
            sk_lookup_id = output_key_id if shifted else key_id
            sk = SHIFT_LONGPRESS.get(sk_lookup_id) if shifted else LONGPRESS.get(key_id)
            keys.append(key_obj(output_key_id, KEY_LABELS.get(text, text), hint="" if sk else None, layer="default" if shifted else None, sk=sk))
        if row_id == 3:
            keys.append(key_obj("K_BKSP", "*BkSp*", sp=1, width=120))
        elif row_id == 2 and len(pairs) < 10:
            keys.append(spacer(layer_id, row_id))
        layout_rows.append(row(row_id, keys))

    layout_rows.append(
        row(
            4,
            [
                key_obj("K_NUMLOCK", "123", sp=1, nextlayer="numeric", width=140),
                key_obj("K_LOPT", "*Menu*", sp=1, width=120),
                key_obj("K_SPACE", "", width=520),
                char_key(">" if shifted else ".", width=100, layer="default" if shifted else None),
                key_obj("K_ENTER", "*Enter*", sp=1, width=140),
            ],
        )
    )
    return {"id": layer_id, "row": layout_rows}


def numeric_layer() -> dict:
    layout_rows = []
    for row_id, chars in enumerate(NUMERIC_ROWS, start=1):
        keys = [key_obj(output_id(ch), KEY_LABELS.get(ch, ch), sk=LONGPRESS.get(output_id(ch))) for ch in chars]
        if row_id == 3:
            keys.insert(0, key_obj("K_SYMBOLS", "ABC", sp=1, nextlayer="default", width=120))
            keys.append(key_obj("K_BKSP", "*BkSp*", sp=1, width=120))
        elif len(chars) < 10:
            keys.append(spacer("numeric", row_id))
        layout_rows.append(row(row_id, keys))
    layout_rows.append(
        row(
            5,
            [
                key_obj("K_LCONTROL", "diac", sp=1, nextlayer="diacritics", width=180),
                key_obj("K_LOPT", "*Menu*", sp=1, width=120),
                key_obj("K_SPACE", "", width=440),
                key_obj("K_ENTER", "*Enter*", sp=1, width=140),
            ],
        )
    )
    return {"id": "numeric", "row": layout_rows}


def diacritics_layer() -> dict:
    layout_rows = []
    for row_id, chars in enumerate(DIACRITIC_ROWS, start=1):
        keys = [char_key(ch) for ch in chars]
        if row_id == 1:
            keys.append(key_obj("K_BKSP", "*BkSp*", sp=1, width=120))
        else:
            keys.append(spacer("diacritics", row_id))
        layout_rows.append(row(row_id, keys))
    layout_rows.append(
        row(
            3,
            [
                key_obj("K_SYMBOLS", "ABC", sp=1, nextlayer="default", width=140),
                key_obj("K_LCONTROL", "123", sp=1, nextlayer="numeric", width=140),
                key_obj("K_LOPT", "*Menu*", sp=1, width=120),
                key_obj("K_SPACE", "", width=360),
                key_obj("K_ENTER", "*Enter*", sp=1, width=140),
            ],
        )
    )
    return {"id": "diacritics", "row": layout_rows}


def make_layout() -> dict:
    phone = {
        "displayUnderlying": False,
        "fontsize": "1.25em",
        "font": FONT_STACK,
        "layer": [
            base_layer("default", PHONE_ROWS, shifted=False),
            base_layer("shift", SHIFT_ROWS, shifted=True),
            numeric_layer(),
            diacritics_layer(),
        ],
    }
    tablet = json.loads(json.dumps(phone))
    tablet["fontsize"] = "1.3em"
    tablet["font"] = FONT_STACK
    return {"phone": phone, "tablet": tablet}


def collect_unicode_keys(layout: dict) -> list[str]:
    chars: set[str] = {ch for ch in SPECIALS if len(ch) == 1}
    for text, key_id in FIXED_CUSTOM_IDS.items():
        CUSTOM_OUTPUTS[key_id] = text
    for text in SPECIALS:
        if text in CUSTOM_IDS or len(text) > 1:
            CUSTOM_OUTPUTS[custom_key_id(text)] = text

    def walk(node: object) -> None:
        if isinstance(node, dict):
            key_id = node.get("id")
            if isinstance(key_id, str) and key_id.startswith("U_"):
                codepoint = int(key_id[2:], 16)
                if 0xE000 <= codepoint <= 0xF8FF:
                    return
                chars.add(chr(codepoint))
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(layout)
    return sorted(chars, key=lambda ch: ord(ch))


def wrapped_store(name: str, values: Iterable[str]) -> str:
    parts = list(values)
    if not parts:
        return f"store({name})"
    first, rest = parts[:8], parts[8:]
    lines = [f"store({name}) " + " ".join(first) + (" \\" if rest else "")]
    for index in range(0, len(rest), 8):
        suffix = " \\" if index + 8 < len(rest) else ""
        lines.append("  " + " ".join(rest[index : index + 8]) + suffix)
    return "\n".join(lines)


def write_keyboard_source(layout: dict) -> None:
    chars = collect_unicode_keys(layout)
    custom_rules = [
        f"+ [{key_id}] > {output_codepoints(text)}"
        for key_id, text in sorted(CUSTOM_OUTPUTS.items())
    ]
    kmn = "\n".join(
        [
            f"store(&VERSION) '10.0'",
            f"store(&NAME) '{KEYBOARD_NAME}'",
            "store(&COPYRIGHT) 'MIT'",
            "store(&MESSAGE) 'ASCII keyboard with Ugaritic transliteration long-press characters.'",
            "store(&TARGETS) 'any'",
            f"store(&LAYOUTFILE) '{KEYBOARD_ID}.keyman-touch-layout'",
            f"store(&KEYBOARDVERSION) '{VERSION}'",
            "",
            "begin Unicode > use(main)",
            "",
            wrapped_store("touch_key", [f"[{unicode_id(ch)}]" for ch in chars]),
            wrapped_store("touch_out", [unicode_out(ch) for ch in chars]),
            "",
            "group(main) using keys",
            *custom_rules,
            "+ any(touch_key) > index(touch_out, 1)",
            "",
        ]
    )
    (SOURCE / f"{KEYBOARD_ID}.kmn").write_text(kmn, encoding="utf-8")


def write_package_source() -> None:
    kps = f"""<?xml version="1.0" encoding="utf-8"?>
<Package>
  <System>
    <FileVersion>7.0</FileVersion>
  </System>
  <Options>
    <ReadMeFile>readme.htm</ReadMeFile>
    <WelcomeFile>welcome/welcome.htm</WelcomeFile>
    <FollowKeyboardVersion/>
  </Options>
  <Info>
    <Name URL="">{PACKAGE_NAME}</Name>
    <Copyright URL="">MIT</Copyright>
    <Author URL="">Ugaritic transliteration project</Author>
    <Version URL="">{VERSION}</Version>
    <Description URL="">ASCII keyboard with long-press access to Ugaritic transliteration and editorial characters.</Description>
  </Info>
  <Files>
    <File>
      <Name>../build/{KEYBOARD_ID}.js</Name>
      <Description>Keyboard {PACKAGE_NAME}</Description>
      <CopyLocation>0</CopyLocation>
      <FileType>.js</FileType>
    </File>
    <File>
      <Name>readme.htm</Name>
      <Description>Readme</Description>
      <CopyLocation>0</CopyLocation>
      <FileType>.htm</FileType>
    </File>
    <File>
      <Name>welcome/welcome.htm</Name>
      <Description>Welcome</Description>
      <CopyLocation>0</CopyLocation>
      <FileType>.htm</FileType>
    </File>
  </Files>
  <Keyboards>
    <Keyboard>
      <ID>{KEYBOARD_ID}</ID>
      <Languages>
        <Language ID="uga">Ugaritic</Language>
      </Languages>
    </Keyboard>
  </Keyboards>
  <Strings/>
</Package>
"""
    (SOURCE / f"{KEYBOARD_ID}.kps").write_text(kps, encoding="utf-8")


def write_docs() -> None:
    readme = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><title>{PACKAGE_NAME}</title></head>
<body>
<h1>{PACKAGE_NAME}</h1>
<p>Type normal ASCII on the main keyboard. Shifted letter keys output capital ASCII letters.</p>
<p>Long-press common base letters for transliteration characters. Shift first, then long-press the capital base letter for capital transliteration characters.</p>
<p>The main layer includes ʔ, ʕ, and ø. Long-press ʔ and ʕ for related aleph and ayin marks.</p>
<p>Tap <b>123</b> for punctuation, √, and editorial brackets. The bracket keys labeled ⌜ and ⌝ output ⸢ and ⸣.</p>
<p>Tap <b>diac</b> for combining marks. Combining marks output the mark itself; the dotted circle is shown only as a key label. Tap <b>ABC</b> to return to the main keyboard.</p>
</body>
</html>
"""
    welcome = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><title>{PACKAGE_NAME}</title></head>
<body>
<h1>{PACKAGE_NAME}</h1>
<p>Installed. Use long-press variants on ASCII keys. Tap 123 → diac for combining marks.</p>
</body>
</html>
"""
    (SOURCE / "readme.htm").write_text(readme, encoding="utf-8")
    (SOURCE / "welcome" / "welcome.htm").write_text(welcome, encoding="utf-8")


def write_project_readme() -> None:
    text = f"""# semitic-keyman

Keyman keyboard source for the **{PACKAGE_NAME}** package for iOS/Android/Web touch keyboards.

The installable iOS package is:

```text
build/{KEYBOARD_ID}.kmp
```

## Build

Build with Keyman's compiler. `build.sh` uses a global `kmc` if available and falls back to `npx -y @keymanapp/kmc`.

```sh
./build.sh
```

To install `kmc` globally instead:

```sh
npm install -g @keymanapp/kmc
```

Install it on iPhone by opening the `.kmp` file with the Keyman app, or from Keyman: Settings → Install From File.

## Layout

- Language: Ugaritic (`uga`).
- Spacebar label: `Ugaritic - Transliteration`.
- Main layer: normal ASCII letters, plus visible `Tab`, `ʔ`, `ʕ`, and `ø`.
- Shift layer: capital ASCII letters; shifted `.` outputs `>`, shifted `ʔ` outputs `ʾ`, and shifted `ʕ` outputs `ʿ`.
- Long-press: transliteration characters, including vowel variants, capital variants from shifted base letters, `v`/`V` placeholder-vowel variants, `ᵥ`, `Ŧ/ŧ`, `Ž/ž`, `S̀/s̀`, bracket variants `⟨` / `⟩`, and `ḇ ḡ ḵ p̄` plus `Ḇ Ḡ Ḵ P̄`.
- `123`: ASCII numbers, punctuation, `√`, and editorial brackets `⸢` / `⸣`.
- `diac`: combining marks, with an `ABC` key to return to the main layer.

The layout requests Calibri first and falls back to the iOS system font stack. Combining-mark keys display a dotted circle, but output only the combining mark. The bracket keys are labeled `⌜` and `⌝` for font compatibility, but output `⸢` and `⸣`.
"""
    (ROOT / "README.md").write_text(text, encoding="utf-8")


def write_build_script() -> None:
    script = f"""#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p build

if command -v kmc >/dev/null 2>&1; then
  KMC=(kmc)
else
  KMC=(npx -y @keymanapp/kmc)
fi

"${{KMC[@]}}" build source/{KEYBOARD_ID}.kmn -o build/{KEYBOARD_ID}.js
"${{KMC[@]}}" build source/{KEYBOARD_ID}.kps -o build/{KEYBOARD_ID}.kmp
"""
    path = ROOT / "build.sh"
    path.write_text(script, encoding="utf-8")
    path.chmod(0o755)


def write_gitignore() -> None:
    text = """# Local/editor state
.DS_Store
*.log

# Node package manager cache/dependencies if used locally
node_modules/
.npm/
"""
    (ROOT / ".gitignore").write_text(text, encoding="utf-8")


def main() -> None:
    SOURCE.mkdir(parents=True, exist_ok=True)
    (SOURCE / "welcome").mkdir(parents=True, exist_ok=True)
    layout = make_layout()
    (SOURCE / f"{KEYBOARD_ID}.keyman-touch-layout").write_text(
        json.dumps(layout, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    write_keyboard_source(layout)
    write_package_source()
    write_docs()
    write_project_readme()
    write_build_script()
    write_gitignore()


if __name__ == "__main__":
    main()
