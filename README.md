# Gabriel Berezovsky — Engineering Portfolio

Personal portfolio of mechanical engineering, robotics, thermal engineering,
semiconductors and signal processing projects.

## Preview

Run `python3 -m http.server 8765 --bind 127.0.0.1` in the repository and open
`http://localhost:8765/`. In the original local project folder, `Preview.command`
also starts a cache-disabled preview.

## Update the site

Edit `build.py` for content, `styles.css` for presentation, and `theme.js` and the
project scripts in `assets/` for interactions. Run `python3 build.py` to regenerate
the ten HTML pages. No runtime packages or build service are required by the site.

The generated HTML, stylesheet, JavaScript and project assets can be hosted
directly by GitHub Pages from the repository root. The `.nojekyll` marker keeps the
static site intact. Review the public files before each upload; local project
archives, imported files, raw research recordings and temporary files are not
intended for publication.

The case studies distinguish measured or simulated project results from design
targets, and the P300 report has student identifiers removed.
