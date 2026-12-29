# WxGlance website

The landing page (`index.html`) and privacy policy (`privacy.html`) for WxGlance. Plain HTML and CSS: no build step,
no web fonts, no trackers. Open `index.html` in a browser to see it.

It is meant to be hosted free on GitHub Pages from a separate public repository, because Pages on a private repository
needs a paid GitHub plan.

## Pictures and caching

Every picture and the stylesheet are linked with `?v=DATE` at the end. When you replace a picture, change that date everywhere in `index.html` and `privacy.html`, so browsers fetch the new one instead of an old saved copy.

## When the download is ready

In `index.html`, find `id="dl"`. Put the download address in `href`, remove `aria-disabled="true"`, and change
"Coming soon" to "Download for Windows 11".

## Screenshots

The six grey boxes in the Screenshots section are placeholders, listed in `shots` near the bottom of `index.html`.

## Keep the privacy policy true

If the app starts talking to a new service, or stops, update the table in `privacy.html` and its date before that
version is released.

## The "Your art, the real sky" picture

`three_skies.py` joins the clear, cloudy and snow desktop screenshots of one wallpaper into one continuous picture,
after lining each shot up on the clear one. Run `python three_skies.py CLEAR.png CLOUDY.png SNOW.png assets/shots/2-three-skies.webp --taskbar` (the taskbar comes from the snow shot, so use one whose clock suits a daytime scene)
(it needs Pillow and numpy), then change the `?v=` tag.
