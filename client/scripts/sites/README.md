# /sites/ page (Local businesses, brought online)

The page at `public/sites/index.html` is generated. To add a site:

1. Add a row to `sites.json` (slug, name, kind, area, signature, generic). The card links to `https://dtyutyunik.github.io/preview-<slug>/`.
2. Save a 1120x699 WebP homepage screenshot as `public/sites/img/<slug>.webp`.
3. Run `python3 scripts/sites/gen_sites.py public/sites/index.html` from `client/` (add `--anon` for a version without business names or links).

Cards appear in the order of `sites.json`. The first row's screenshot is the link-preview image.
