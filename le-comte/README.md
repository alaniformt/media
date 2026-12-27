# Le Comte de Croix-Rousse

A little schnauzer's journey with his foster family (Kaight, Alexander and Calli) to his forever home with Eileen and Jarred.

- `site/`: the published website. `index.html` is the page-turning picture book, `scroll.html` is the one-long-page version, and the PDF and MP4 sit beside them.
- `src/story.json`: all the story text, chapters and photo order.
- `src/build.py`: rebuilds the website, PDF and video from `story.json` and `site/img/`.

## Adding the handover photos

1. Replace these two files (any size, straight from the phone):
   - `site/img/home-together.jpg`: Kaight and Alexander with Eileen and Jarred
   - `site/img/home-family.jpg`: Eileen and Jarred (with their own schnauzer, if they're in it)
2. From this folder, run `python3 src/build.py all` (about 2 minutes; the website alone is `python3 src/build.py site`, a few seconds).
3. Commit and push. If Netlify is linked to this repository (base directory `le-comte`), it republishes automatically.

Needs Python 3 with Pillow and reportlab, plus ffmpeg for the video.
