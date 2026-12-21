"""Fill the "Latest from our blog" cards on blog.html from the lab's Substack feed.

Run by the deploy workflow just before upload, so the live page always lists the newest
posts. If the feed can't be read, blog.html is left unchanged (it keeps its built-in card).

Usage: python scripts/update_blog.py [path/to/blog.html]
"""
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

FEED_URL = "https://raainlab.substack.com/feed"
MAX_POSTS = 6
START = re.compile(r"(<!-- BLOG-POSTS:START[^>]*-->)(.*?)(\s*<!-- BLOG-POSTS:END -->)", re.S)


def safe_url(url):
    url = (url or "").strip()
    return html.escape(url, quote=True) if url.startswith("https://") else ""


def summary(text, limit=160):
    text = re.sub(r"<[^>]+>", " ", html.unescape(text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + "…"


def card(item):
    title = html.escape(item.findtext("title", "").strip())
    link = safe_url(item.findtext("link"))
    if not title or not link:
        return ""
    try:
        date = parsedate_to_datetime(item.findtext("pubDate", "")).strftime("%B %-d, %Y")
    except (TypeError, ValueError):
        date = ""
    enclosure = item.find("enclosure")
    image = safe_url(enclosure.get("url")) if enclosure is not None else ""
    image = image.replace(",w_256,", ",w_800,")  # Substack's feed images are thumbnails
    desc = html.escape(summary(item.findtext("description")))
    img_tag = f'\n          <img src="{image}" alt="" loading="lazy">' if image else ""
    date_tag = f'\n            <span class="post-date">{date}</span>' if date else ""
    desc_tag = f"\n            <p>{desc}</p>" if desc else ""
    return f'''
        <a class="post-card" href="{link}" target="_blank" rel="noopener">{img_tag}
          <div class="post-card-body">{date_tag}
            <h3>{title}</h3>{desc_tag}
            <span class="post-more">Read on Substack &rarr;</span>
          </div>
        </a>'''


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "blog.html"
    try:
        req = urllib.request.Request(FEED_URL, headers={"User-Agent": "raain-lab-website-build"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            root = ET.fromstring(resp.read())
    except Exception as exc:  # network or parse problem: keep the page as it is
        print(f"Could not read the blog feed ({exc}); leaving blog.html unchanged.")
        return
    cards = "".join(card(i) for i in list(root.iter("item"))[:MAX_POSTS])
    if not cards:
        print("The blog feed has no posts; leaving blog.html unchanged.")
        return
    page = open(path, encoding="utf-8").read()
    block = f'\n      <div class="grid grid-3 post-grid">{cards}\n      </div>'
    new, n = START.subn(lambda m: m.group(1) + block + m.group(3), page, count=1)
    if not n:
        sys.exit("blog.html is missing the BLOG-POSTS markers.")
    open(path, "w", encoding="utf-8").write(new)
    print(f"Updated the blog posts in {path}.")


if __name__ == "__main__":
    main()
