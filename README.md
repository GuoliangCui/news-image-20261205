# news-image-20261205

Entry for make.fun's "Sum up 5 December's world news in one image".

`main.py` copies `entry.png` to `/output/entry.png` (or to
`$MAKEFUN_OUTPUT_DIR/entry.png` for local runs). The image is a
newspaper front page for Friday 5 December 2026 with the day's four
biggest stories, each illustrated and captioned:

- Sarov, Russia — explosion at the nuclear research centre, 5 dead
- Kyiv — Russian strikes kill 25, German embassy building damaged
- Bitcoin in free fall — crashes under $50,000
- Papua, Indonesia — unrest death toll hits 62

`build_image.py` is the script that composed `entry.png` from the
text-free panel illustration in `panels.png` (masthead, date and
caption bars). It is kept for transparency; the entry itself only
needs `main.py` and `entry.png`.

License: MIT (see LICENSE).
