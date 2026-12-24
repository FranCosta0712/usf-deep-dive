# DEEP DIVE

[Open the live educator field guide](https://usfdeepdive.netlify.app/)

Engineering Solutions for Life Below Water is a six-section field guide for high school science educators. The case study follows Interceptor 007 at Ballona Creek from watershed to machine to public investment.

## Open and build

Open `dist/index.html` directly. All images, diagrams, styles and scripts are bundled. Source links require an internet connection.

Run `python build.py` from this directory after editing content. The generator uses Python 3.12 and the standard library. To serve the site on your computer, run `python -m http.server 8000 --bind 127.0.0.1 --directory dist` and open `http://127.0.0.1:8000/`.

For hosting, publish the contents of `dist/` as a static site. Serve `index.html` at the root and configure the host to serve `404.html` for missing pages if needed. The Netlify configuration builds the pages and publishes `dist/`. Use Print activity on the Educator Toolkit to print or save the activity as a PDF.

## Update the evidence

- Update the capture amount, pounds, start date and reporting date together in `sources.py`. Keep the scope as trash and debris and check the newest County update.
- Update design, mooring, subtotal and operations entries in `sources.py` from the County FAQ. Keep the cost basis and units in the public text.
- Each source record contains the reference, link, claim, scope, method, limitations and use on the site. `build.py` generates references and inline citations from those records. Update the corresponding timeline or explanations in `build.py` when the underlying evidence changes.
- Original diagrams, responsive styles and the print control live in `dist/`. The photo is Motaykay’s *Interceptor Original 007*, resized to WebP and distributed under CC BY-SA 4.0. The site links to the original and license.
- Run `node --check dist/guide.js` and `python verify.py` after building. The latter uses Microsoft Edge, Playwright and pypdf (`python -m pip install playwright pypdf`).

## Team review

- Franco reviews electrical hardware, controls, the source ledger and consistency across sections.
- Brentton reviews booms, conveyor, moorings, storm behavior, the schematic and the tray challenge.
- Ty reviews sensing and alerts, site navigation, interactivity and accessibility.
- All three review economics and conclusions. The division above is a handoff for human review.

