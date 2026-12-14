# pennerbajac.com

Static website for Penner-Bajac, hosted on Cloudflare (Workers static assets).

- Page content lives in `src/pages/` (one file per page). Header, footer, meta tags and schema live in `tools/build.py`.
- After any change run `python3 tools/build.py`, which writes the finished site to `public/`. Commit both.
- Copy master: Google Doc "GP pennerbajac.com" (English master; German and Spanish follow).
- Fonts are self-hosted (no Google Fonts requests, GDPR-friendly).

## Launch checklist
1. Remove the `X-Robots-Tag` line in `public/_headers`.
2. Replace `public/robots.txt` with `Allow: /` plus `Sitemap: https://pennerbajac.com/sitemap.xml`.
3. Move the Imprint and Privacy policy texts over from the old site.
4. Add redirects for old URLs (`/de/`, `/es/`, `/imprint/`, `/privacy-policy/`).
5. Point the pennerbajac.com domain to the Worker.
