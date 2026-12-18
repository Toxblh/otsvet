# Otsvet — the site

The presentation site of [Otsvet](https://toxblh.github.io/otsvet/): your Android phone's calls on your Linux desktop.
Plain HTML and CSS, served by GitHub Pages from `main` as they are.

- `index.html` (English) and `ru/index.html` (Russian) are written by `python3 tools/pages.py` from one template:
  edit the template, run it, commit both.
- `img/`: screenshots of the call window (`otsvet-call --demo… --shot FILE`, made-up people and numbers), light and
  dark, English and Russian; `android-main.png`, the phone app with its id hidden.

The apps: [otsvet-linux](https://github.com/Toxblh/otsvet-linux) · [otsvet-android](https://github.com/Toxblh/otsvet-android).
