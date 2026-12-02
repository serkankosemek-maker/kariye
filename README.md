# Kariye

**The first pixels in history: a tribute to the Kariye (Chora) mosaics.**

![Kariye Regular](documentation/kariye-regular.png)

Byzantine mosaics are pixel art that is many centuries old: every stone (tessera) is a pixel. In Kariye every pixel is such a stone, slightly turned, with uneven edges and a size of its own. The letters are laid on the same pixel skeleton as [Modul](https://github.com/serkankosemek-maker/modul).

![Living texture](documentation/kariye-living.png)

## Living texture

Every letter and figure has four tilings. While you type, the font switches between them (OpenType `calt`), so two identical letters side by side are never copies of each other. `calt` is on by default in browsers, Illustrator, InDesign and Figma.

## Family

| Style | Stems |
|---|---|
| **Kariye Light** | one tessera thick |
| **Kariye Regular** | two tesserae thick |

![Kariye Light](documentation/kariye-light.png)

## Specs

- Cap height 10 px, x-height 7 px, ascenders 11 px, descender 3 px; 1 pixel = 128 units of a 2048-unit em; default line height 1.25 em
- A display face: headlines, posters, packaging. Best at 64 px and above
- Latin: Turkish and all Western, Central and Eastern European alphabets (GF Latin Core), 361 characters plus 14 combining marks
- OpenType: `calt` (living texture), `kern`, `tnum` (tabular figures), `zero` (slashed zero), `ccmp`, `mark`, `mkmk`

## Building

The letters are defined pixel by pixel in Python (`sources/glifler.py`, `sources/genis.py`) and shared with Modul. `sources/mozaik.py` lays every pixel as a tessera; the randomness is seeded, so every build gives exactly the same fonts.

```
cd sources
pip install -r requirements.txt
python kariye.py ../fonts   # writes fonts/ttf and fonts/woff2
```

### UFO sources

`sources/ufo/` holds editable UFO sources for all 2 fonts, for font editors and for the Google Fonts toolchain. They are generated from the Python sources by `sources/ufo.py`, which runs the build and exports every font with its exact OpenType feature code (`features.fea`), so the two never drift apart. Built with fontmake or gftools, the UFOs give the same glyphs, metrics, features and shaping as the Python build.

```
cd sources
python ufo.py ../fonts          # rebuilds the fonts and regenerates the UFO sources
gftools builder config.yaml     # builds the fonts from the UFO sources (Google Fonts toolchain)
```

## License

Copyright 2026 The Kariye Project Authors. This Font Software is licensed under the SIL Open Font License, Version 1.1 (see `OFL.txt`). The license is also available with a FAQ at https://openfontlicense.org

## Author

Serkan KÖSEMEK, Istanbul. More: [barkodyap.com/font](https://barkodyap.com/font)

---

**Türkçe:** Kariye, Kariye (Chora) mozaiklerine saygı duruşu olan bir piksel fonttur; her piksel bir mozaik taşıdır. Ücretsizdir; SIL Open Font License 1.1 ile kişisel ve ticari işlerde kullanılabilir, değiştirilebilir ve dağıtılabilir.
