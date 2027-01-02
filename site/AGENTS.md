# tyranny.me

A single static page listing Tyranny's projects, served by Cloudflare Workers static assets. There is no build step and no Worker script.

## Files

- `public/index.html`: the whole page. CSS, icons, the lettering and one small script are inlined.
- `public/spells.html`: the results behind the home page's Spells, at `tyranny.me/spells`.
- `public/attention.html`: the essay "Who's waiting on me?", at `tyranny.me/attention`. No script. Each essay gets its own page and one link in the home page's "Essays" line.
- `public/palette.html`: "The same five colors, 49 times", at `tyranny.me/palette`. No script. Its photo, `shelters.webp`, loads after the text.
- `public/loreproof.html`: "The dead can teach", about Loreproof's trial and tests, at `tyranny.me/loreproof`. No script.
- `public/404.html`: self-contained not-found page, served by `not_found_handling`. No script.
- `public/_headers`: CSP and caching.
- `public/sitemap.xml`: this site's pages with their dates, and the home page of every Tyranny site. Add a new site or page there.
- `public/robots.txt`: names the sitemap. Cloudflare puts its own part in front of it.
- `public/favicon.png`, `apple-touch-icon.png`, `og.jpg`, `og-spells.jpg`, `og-attention.jpg`, `og-palette.jpg`, `og-loreproof.jpg`: icons and the share images. None of them block rendering.
- `csp.py`: allows the pages' scripts in `_headers` by their hashes.
- `wrangler.jsonc`: assets-only config, with custom domains for `tyranny.me` and `www.tyranny.me`.

## Run and deploy

```sh
python3 csp.py    # after any change to a script, or the browser refuses to run it
wrangler dev      # http://localhost:8787
wrangler deploy
```

## Voice

Write plainly. Say what the thing does, where it runs and what it costs, in everyday words. One short line per project. This goes for the page, the profile README and commit messages.

## Speed is the point

The page must render in one round trip: `index.html` stays under 14,000 bytes compressed and is the only request before it can be read. Keep it that way:

- No web fonts, frameworks, external requests or extra files.
- Everything is readable at first paint, and without the script. The script only adds motion.
- New icons go inline: an SVG, or a WebP data URI of 2 KB or less.
- Images keep `width` and `height` so nothing shifts while they load.
- Text uses only sizes and weights the page already has: each new one delays the first paint.
- Notes on the CSS go here, since a comment in the page costs bytes too. The arrow in Spells is drawn, because many system fonts have none.
- Check the compressed size after edits: `brotli -q 5 -c public/index.html | wc -c`.

## The look

A black pool, white lettering, and red ripples that answer what the visitor does.

- Motion runs when the page opens and when someone points or scrolls. Then it settles: an untouched page runs no animation and no script, and a hidden tab runs nothing.
- `prefers-reduced-motion` gets the same page, still.
- Small text keeps at least 4.5:1 contrast. Links stay at least 44 px high.

## How the pieces are made

- **Lettering** is an inline SVG outline, so it needs no font.
- **Project icons** come from each project's own repo: Minv's `site/public/favicon.svg`, Blossom's `public/icon.png`, Showby's `packages/web/icon.svg`, and `site/public/automodel.svg`, `automedia.svg`, `autoasset.svg` and `automusic.svg` from any of those four. Firecrest's three stripes are the mark in her `demo/index.html`.
- **Spells** show real results only: how much of the job got done, without the spell and with it, on each model. A spell nobody has tested doesn't go on the page.
- **Smaller projects** go in the Smaller list: a link to the repo and one line, no icon.

## Caching and security

- The HTML is cached for 5 minutes with `stale-while-revalidate`, so returning visitors may see an update one visit late.
- `style-src 'unsafe-inline'` is allowed because CSS is inlined. Each page's one script is allowed by its hash; every other script is blocked.
- `www.tyranny.me` serves the same page with a canonical link to `tyranny.me`. A real redirect needs a Cloudflare Redirect Rule.
