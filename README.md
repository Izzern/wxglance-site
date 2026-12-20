# WxGlance website

The landing page (`index.html`) and privacy policy (`privacy.html`) for WxGlance. Plain HTML and CSS: no build step,
no web fonts, no trackers. Open `index.html` in a browser to see it.

It is meant to be hosted free on GitHub Pages from a separate public repository, because Pages on a private repository
needs a paid GitHub plan.

## When the download is ready

In `index.html`, find `id="dl"`. Put the download address in `href`, remove `aria-disabled="true"`, and change
"Coming soon" to "Download for Windows 11".

## Screenshots

The six grey boxes in the Screenshots section are placeholders, listed in `shots` near the bottom of `index.html`.

## Keep the privacy policy true

If the app starts talking to a new service, or stops, update the table in `privacy.html` and its date before that
version is released.
