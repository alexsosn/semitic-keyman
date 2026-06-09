# semitic-keyman

Keyman keyboard source for the **Ugaritic Transliteration Keyboard** package for iOS/Android/Web touch keyboards.

The installable iOS keyboard package is:

```text
build/ugaritic_translit.kmp
```

The optional predictive-text dictionary package is:

```text
build/dulat.uga.wordlist.model.kmp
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

Install both `.kmp` files to use the keyboard together with the DULAT autocomplete dictionary.

## Dictionary

The dictionary is a Keyman wordlist lexical model for Ugaritic (`uga`). Its source TSV is generated from DULAT lemmas and forms, with UDB concordance counts used as frequencies:

```sh
python3 tools/generate_dictionary.py
```

The generated `source/dulat_wordlist.tsv` includes parallel suggestions for DULAT transliteration, UDB-style transliteration, and cuneiform spellings. This preserves the convention the user is typing: `ảb`, `ab`, and `𐎀𐎁` are separate suggestion rows rather than one normalized output. UDB concordance matching still normalizes DULAT `ả ỉ ủ` to `a i u`, and DULAT `ʔ ʕ` to UDB `ʾ ʿ`, when assigning frequencies.

UDB concordance words are included even when they are absent from DULAT. The generator adds DULAT-style forms for them and generates cuneiform counterparts from the transliteration map. Generic `ʔ/ʾ` falls back to `𐎀`; explicit aleph vowels still map as `ả/ỉ/ủ` → `𐎀/𐎛/𐎜`.

Dictionary lookup normalizes DULAT transliteration, UDB-style transliteration, and cuneiform to the same search key, so typing transliteration can surface both transliteration and cuneiform suggestions. If a DULAT form is absent from UDB concordance, its frequency is taken from the number of DULAT attestations for its entry.

Root articles such as `/ʔ-b-d/` are not suggested as words, but their DULAT verbal forms are included from the `forms` table.

## Layout

- Language: Ugaritic (`uga`).
- Spacebar label: `Ugaritic - Transliteration`.
- Main layer: normal ASCII letters, plus visible `Tab`, `ʔ`, `ʕ`, and `ø`.
- Shift layer: capital ASCII letters; shifted `.` outputs `>`, shifted `ʔ` outputs `ʾ`, and shifted `ʕ` outputs `ʿ`.
- Long-press: transliteration characters, including vowel variants, capital variants from shifted base letters, `v`/`V` placeholder-vowel variants, `ᵥ`, `Ŧ/ŧ`, `Ž/ž`, `S̀/s̀`, bracket variants `⟨` / `⟩`, and `ḇ ḡ ḵ p̄` plus `Ḇ Ḡ Ḵ P̄`.
- `123`: ASCII numbers, punctuation, `√`, and editorial brackets `⸢` / `⸣`.
- `diac`: combining marks, with an `ABC` key to return to the main layer.

The layout requests Calibri first and falls back to the iOS system font stack. Combining-mark keys display a dotted circle, but output only the combining mark. The bracket keys are labeled `⌜` and `⌝` for font compatibility, but output `⸢` and `⸣`.

## Screenshots

These iOS screenshots show the installed keyboard in Keyman and the main long-press surfaces.

| View | Screenshot |
| --- | --- |
| Autocomplete can surface transliteration and cuneiform suggestions. Писать сообщения Ваалу еще никогда не было так просто. | ![Autocomplete suggestions with Ugaritic cuneiform](docs/screenshots/autocomplete-cuneiform-suggestions.jpg) |
| Main ABC layer with cuneiform and transliteration variants under `h`. | ![ABC layer h long-press variants](docs/screenshots/abc-h-longpress.jpg) |
| `v` long-press variants, including vowel-placeholder diacritics and subscript `ᵥ`. | ![ABC layer v long-press variants](docs/screenshots/abc-v-longpress.jpg) |
| `ʕ` long-press variants on the main ABC layer. | ![ABC layer ayin long-press variants](docs/screenshots/abc-ayin-longpress.jpg) |
| `u` long-press variants with the cuneiform sign and vowel diacritics. | ![ABC layer u long-press variants](docs/screenshots/abc-u-longpress.jpg) |
| `e` long-press variants with schwa and vowel diacritics. | ![ABC layer e long-press variants](docs/screenshots/abc-e-longpress.jpg) |
| `123` layer long-press for angle bracket variants. | ![Numeric layer angle bracket long-press](docs/screenshots/numeric-angle-longpress.jpg) |
| Full `123` layer with punctuation, `√`, editorial brackets, and the `diac` key. | ![Numeric layer layout](docs/screenshots/numeric-layout.jpg) |
| Diacritics layer with combining mark keys and `ABC` / `123` navigation. | ![Diacritics layer layout](docs/screenshots/diacritics-layout.jpg) |
| iOS Settings entry showing Keyman as the installed keyboard container. | ![iOS Keyman keyboard entry](docs/screenshots/ios-keyman-keyboard-entry.jpg) |
