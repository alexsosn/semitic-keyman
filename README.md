# semitic-keyman

Keyman keyboard source for the **Ugaritic Transliteration Keyboard** package for iOS/Android/Web touch keyboards.

The installable iOS package is:

```text
build/ugaritic_translit.kmp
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

- Main layer: normal ASCII letters, plus visible `ʔ` and `ʕ`.
- Shift layer: capital ASCII letters; shifted `.` outputs `>`.
- Long-press: transliteration characters, including capital variants from shifted base letters and `ḇ ḡ ḵ p̄` plus `Ḇ Ḡ Ḵ P̄`.
- `123`: ASCII numbers, punctuation, and editorial brackets `⸢` / `⸣`.
- `diac`: combining marks, with an `ABC` key to return to the main layer.

The layout requests Calibri first and falls back to the iOS system font stack. Combining-mark keys display a dotted circle, but output only the combining mark. The bracket keys are labeled `⌜` and `⌝` for font compatibility, but output `⸢` and `⸣`.
