# cheaptherapy.ca

Static directory site on Cloudflare Pages.

- Therapist listings live in `data/therapists.json` (one object per therapist; see `data/therapists.example.json`). Set `"active": false` to hide a listing.
- `functions/api/therapist-signup.js` stores listing requests in the KV namespace bound as `LEADS` (Pages project > Settings > Bindings).
- Build every page: `LISTING_PRICE=39 python3 tools/build/build_all.py .` Edit the builder, not the HTML, or the next build will undo the change.
- Brand, stylesheet, header and footer: `tools/build/theme.py`. Home, concern, city and about pages: `tools/build/pages.py`. Logo: `tools/build/img/favicon.svg`. Tone: institutional and plain, no characters or cartoon art.
- Videos: wording in `tools/build/videos.json`, scenes in `tools/build/video/film.html`, render with `tools/build/video/render.py <name>` (needs `music.py` output at /tmp/w/music.wav).
