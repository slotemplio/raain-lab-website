# Notes for editing this site

- Plain static HTML; every page repeats the same header/nav and footer. A nav or footer change must be made in every page `.html` file (not `news.html`, which is a redirect).
- Shared styles are in `css/style.css`; the mobile menu script is `js/main.js`.
- Images go in `images/`. Resize large photos (aim for under ~300 KB) before adding them.
- Merging to `main` deploys to the live server, so always work on a branch and open a pull request.
- The blog list on `blog.html` (between the BLOG-POSTS markers) is filled from the Substack feed by `scripts/update_blog.py` during each deploy and a daily scheduled run; edit the fallback card there only if the feed format changes.
- Each quarterly newsletter gets its own page (`newsletter-<season>-<year>.html`, images in `images/newsletter/<year>-<season>/`); point the "Quarterly newsletter" feature on `blog.html` at the newest one.
- `news.html` only redirects to `blog.html` so old links keep working.
