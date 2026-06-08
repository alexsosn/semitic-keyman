#!/usr/bin/env python3
"""Generate the CUC transliteration Keyman keyboard source files."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
KEYBOARD_ID = "cuc_translit"
KEYBOARD_NAME = "CUC Transliteration"
VERSION = "1.0.0"


SPECIALS = [
    "ả",
    "ỉ",
    "ủ",
    "ə",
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
]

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

LONGPRESS = {
    "K_A": ["ả"],
    "K_I": ["ỉ"],
    "K_U": ["ủ"],
    "K_E": ["ə"],
    "K_D": ["ð", "ḏ", "Ð", "Ḏ"],
    "K_G": ["ġ", "ģ", "Ġ", "Ģ"],
    "K_H": ["ḥ", "ḫ", "Ḥ", "Ḫ"],
    "K_S": ["ś", "ṣ", "š", "Ś", "Ṣ", "Š"],
    "K_T": ["ṭ", "ṯ", "θ", "ө", "Ṭ", "Ṯ"],
    "K_Z": ["ẓ", "Ẓ"],
    "K_QUOTE": ["ʔ", "ʕ", "ʾ", "ʿ", "ˀ", "ˁ"],
}

PHONE_ROWS = [
    [("K_Q", "q"), ("K_W", "w"), ("K_E", "e"), ("K_R", "r"), ("K_T", "t"), ("K_Y", "y"), ("K_U", "u"), ("K_I", "i"), ("K_O", "o"), ("K_P", "p")],
    [("K_A", "a"), ("K_S", "s"), ("K_D", "d"), ("K_F", "f"), ("K_G", "g"), ("K_H", "h"), ("K_J", "j"), ("K_K", "k"), ("K_L", "l")],
    [("K_Z", "z"), ("K_X", "x"), ("K_C", "c"), ("K_V", "v"), ("K_B", "b"), ("K_N", "n"), ("K_M", "m"), ("K_QUOTE", "'")],
]

SHIFT_ROWS = [
    [("K_Q", "Q"), ("K_W", "W"), ("K_E", "E"), ("K_R", "R"), ("K_T", "T"), ("K_Y", "Y"), ("K_U", "U"), ("K_I", "I"), ("K_O", "O"), ("K_P", "P")],
    [("K_A", "A"), ("K_S", "S"), ("K_D", "D"), ("K_F", "F"), ("K_G", "G"), ("K_H", "H"), ("K_J", "J"), ("K_K", "K"), ("K_L", "L")],
    [("K_Z", "Z"), ("K_X", "X"), ("K_C", "C"), ("K_V", "V"), ("K_B", "B"), ("K_N", "N"), ("K_M", "M"), ("K_QUOTE", '"')],
]

NUMERIC_ROWS = [
    list("1234567890"),
    list("@#$%&+-*/"),
    list("()[]{}<>"),
    list(".,:;!?=_"),
]

MARK_ROWS = [
    ["ả", "ỉ", "ủ", "ə", "ʔ", "ʕ", "ʾ", "ʿ", "ˀ", "ˁ"],
    ["ð", "ḏ", "ġ", "ģ", "ḥ", "ḫ", "ś", "ṣ", "š"],
    ["ṭ", "ṯ", "ө", "θ", "ẓ", "⸢", "⸣"],
    ["\u0357", "\u0351", "\u0300", "\u0301", "\u0304", "\u0302", "\u030c", "\u0306", "\u030a"],
    ["\u0323", "\u0331", "\u032e"],
]


def unicode_id(char: str) -> str:
    if len(char) != 1:
        raise ValueError(f"Expected a single code point, got {char!r}")
    return f"U_{ord(char):04X}"


def unicode_out(char: str) -> str:
    return f"U+{ord(char):04X}"


def key_obj(key_id: str, text: str, *, layer: str | None = None, width: int | None = None, sp: int | None = None, nextlayer: str | None = None, sk: list[str] | None = None) -> dict:
    obj: dict[str, object] = {"id": key_id, "text": text}
    if layer is not None:
        obj["layer"] = layer
    if width is not None:
        obj["width"] = width
    if sp is not None:
        obj["sp"] = sp
    if nextlayer is not None:
        obj["nextlayer"] = nextlayer
    if sk:
        obj["sk"] = [{"text": COMBINING_LABELS.get(ch, ch), "id": unicode_id(ch)} for ch in sk]
    return obj


def char_key(char: str, *, width: int | None = None, layer: str | None = None) -> dict:
    return key_obj(unicode_id(char), COMBINING_LABELS.get(char, char), width=width, layer=layer)


def row(row_id: int, keys: list[dict]) -> dict:
    return {"id": row_id, "key": keys}


def base_layer(layer_id: str, rows: list[list[tuple[str, str]]], *, shifted: bool) -> dict:
    layout_rows = []
    for row_id, pairs in enumerate(rows, start=1):
        keys = []
        if row_id == 3:
            keys.append(key_obj("K_SHIFT", "*Shift*", sp=2 if shifted else 1, nextlayer="default" if shifted else "shift", width=120))
        for key_id, text in pairs:
            keys.append(key_obj(key_id, text, layer="default" if shifted else None, sk=LONGPRESS.get(key_id)))
        if row_id == 3:
            keys.append(key_obj("K_BKSP", "*BkSp*", sp=1, width=120))
        layout_rows.append(row(row_id, keys))

    layout_rows.append(
        row(
            4,
            [
                key_obj("K_NUMLOCK", "123", sp=1, nextlayer="numeric", width=140),
                key_obj("K_LOPT", "*Menu*", sp=1, width=120),
                key_obj("K_SPACE", "", width=520),
                key_obj("K_PERIOD", ".", sk=[",", "?", "!"], width=100),
                key_obj("K_ENTER", "*Enter*", sp=1, width=140),
            ],
        )
    )
    return {"id": layer_id, "row": layout_rows}


def numeric_layer() -> dict:
    layout_rows = []
    for row_id, chars in enumerate(NUMERIC_ROWS, start=1):
        keys = [char_key(ch) for ch in chars]
        if row_id == 3:
            keys.insert(0, key_obj("K_SYMBOLS", "ABC", sp=1, nextlayer="default", width=120))
            keys.append(key_obj("K_BKSP", "*BkSp*", sp=1, width=120))
        layout_rows.append(row(row_id, keys))
    layout_rows.append(
        row(
            5,
            [
                key_obj("K_LCONTROL", "marks", sp=1, nextlayer="marks", width=180),
                key_obj("K_LOPT", "*Menu*", sp=1, width=120),
                key_obj("K_SPACE", "", width=440),
                key_obj("K_ENTER", "*Enter*", sp=1, width=140),
            ],
        )
    )
    return {"id": "numeric", "row": layout_rows}


def marks_layer() -> dict:
    layout_rows = []
    for row_id, chars in enumerate(MARK_ROWS, start=1):
        keys = [char_key(ch) for ch in chars]
        if row_id == 3:
            keys.insert(0, key_obj("K_SYMBOLS", "ABC", sp=1, nextlayer="default", width=120))
            keys.append(key_obj("K_BKSP", "*BkSp*", sp=1, width=120))
        layout_rows.append(row(row_id, keys))
    layout_rows.append(
        row(
            6,
            [
                key_obj("K_LCONTROL", "123", sp=1, nextlayer="numeric", width=180),
                key_obj("K_LOPT", "*Menu*", sp=1, width=120),
                key_obj("K_SPACE", "", width=440),
                key_obj("K_ENTER", "*Enter*", sp=1, width=140),
            ],
        )
    )
    return {"id": "marks", "row": layout_rows}


def make_layout() -> dict:
    phone = {
        "displayUnderlying": False,
        "fontsize": "0.9em",
        "layer": [
            base_layer("default", PHONE_ROWS, shifted=False),
            base_layer("shift", SHIFT_ROWS, shifted=True),
            numeric_layer(),
            marks_layer(),
        ],
    }
    tablet = json.loads(json.dumps(phone))
    tablet["fontsize"] = "1em"
    return {"phone": phone, "tablet": tablet}


def collect_unicode_keys(layout: dict) -> list[str]:
    chars: set[str] = set(SPECIALS)

    def walk(node: object) -> None:
        if isinstance(node, dict):
            key_id = node.get("id")
            if isinstance(key_id, str) and key_id.startswith("U_"):
                chars.add(chr(int(key_id[2:], 16)))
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
    kmn = "\n".join(
        [
            f"store(&VERSION) '10.0'",
            f"store(&NAME) '{KEYBOARD_NAME}'",
            "store(&COPYRIGHT) 'MIT'",
            "store(&MESSAGE) 'ASCII keyboard with CUC transliteration long-press characters.'",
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
    <Name URL="">{KEYBOARD_NAME}</Name>
    <Copyright URL="">MIT</Copyright>
    <Author URL="">CUC project</Author>
    <Version URL="">{VERSION}</Version>
    <Description URL="">ASCII keyboard with long-press access to Ugaritic transliteration and editorial characters used in CUC review.</Description>
  </Info>
  <Files>
    <File>
      <Name>../build/{KEYBOARD_ID}.js</Name>
      <Description>Keyboard {KEYBOARD_NAME}</Description>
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
        <Language ID="en">English</Language>
      </Languages>
    </Keyboard>
  </Keyboards>
  <Strings/>
</Package>
"""
    (SOURCE / f"{KEYBOARD_ID}.kps").write_text(kps, encoding="utf-8")


def write_docs() -> None:
    readme = """<!doctype html>
<html>
<head><meta charset="utf-8"><title>CUC Transliteration Keyboard</title></head>
<body>
<h1>CUC Transliteration Keyboard</h1>
<p>Type normal ASCII on the main keyboard. Long-press common base letters for transliteration characters: a, i, u, e, d, g, h, s, t, z, and the apostrophe key.</p>
<p>Tap <b>123</b>, then <b>marks</b>, for combining marks and editorial brackets. Combining marks output the mark itself; the dotted circle is shown only as a key label.</p>
</body>
</html>
"""
    welcome = """<!doctype html>
<html>
<head><meta charset="utf-8"><title>CUC Transliteration</title></head>
<body>
<h1>CUC Transliteration</h1>
<p>Installed. Use long-press variants on ASCII keys or open the marks layer from 123 → marks.</p>
</body>
</html>
"""
    (SOURCE / "readme.htm").write_text(readme, encoding="utf-8")
    (SOURCE / "welcome" / "welcome.htm").write_text(welcome, encoding="utf-8")


def write_project_readme() -> None:
    text = f"""# semitic-keyman

Keyman keyboard source for Semitic transliteration, currently packaged as **{KEYBOARD_NAME}** for iOS/Android/Web touch keyboards.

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

- Main layer: normal ASCII letters with long-press transliteration variants.
- `123`: ASCII numbers and punctuation.
- `marks`: combining marks and editorial brackets.

Combining-mark keys display a dotted circle, but output only the combining mark.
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
