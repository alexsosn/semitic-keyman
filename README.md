# semitic-keyman

Keyman keyboard source for Semitic transliteration, currently packaged as **CUC Transliteration** for iOS/Android/Web touch keyboards.

The installable iOS package is:

```text
build/cuc_translit.kmp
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
