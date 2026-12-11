"""article.md → index.html (Medium "Import a story" pulls text + images from the published page).
Run: ~/.openclaw/workspace/.venv-techwithgul/bin/python build_html.py"""
import re, markdown, html, os
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, "article.md")).read()
title = re.search(r"\*\*Chosen headline:\*\* (.+)", src).group(1).strip()
sub = re.search(r"\*\*Subtitle:\*\* (.+)", src).group(1).strip()
body = src[src.index("**Subtitle:**"):]; body = body[body.index("\n") + 1:]
def fig(m):
    alt, url, cap = m.group(1), m.group(2), m.group(3)
    c = f"<figcaption>{html.escape(cap)}</figcaption>" if cap else ""
    return f'\n<figure><img src="{url}" alt="{html.escape(alt)}" loading="lazy">{c}</figure>\n'
body = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)\n(?:\*([^*\n]+)\*)?", fig, body)
h = markdown.markdown(body, extensions=["extra", "sane_lists"])
og = "https://guljabeen.github.io/TWG-AgentKit/articles/ai-water-one-question/images/00-cover.jpg"
css = """body{margin:0;background:#fbfaf7;color:#1b1d23;font:19px/1.7 Georgia,'Times New Roman',serif}
main{max-width:720px;margin:0 auto;padding:48px 20px 80px}
h1{font:800 40px/1.15 -apple-system,'Helvetica Neue',Arial,sans-serif;margin:0 0 12px}
.subtitle{font:400 22px/1.45 -apple-system,'Helvetica Neue',Arial,sans-serif;color:#555b66;margin:0 0 28px}
h2,h3{font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;line-height:1.25} h2{font-size:28px;margin-top:44px} h3{font-size:22px}
figure{margin:28px 0} figure img{width:100%;height:auto;border-radius:10px;display:block}
figcaption{font:14px/1.4 -apple-system,Arial,sans-serif;color:#6b7280;text-align:center;margin-top:8px}
blockquote{border-left:4px solid #e8177a;margin:20px 0;padding:4px 18px;color:#333} hr{border:0;border-top:1px solid #e5e2dc;margin:36px 0}
a{color:#1a73e8}"""
e = html.escape
page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(sub)}"><meta name="author" content="Gul Jabeen">
<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(sub)}">
<meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<style>{css}</style></head><body><main>
<h1>{e(title)}</h1><p class="subtitle">{e(sub)}</p>
{h}
</main></body></html>"""
open(os.path.join(D, "index.html"), "w").write(page)
print(f"index.html · {page.count('<figure>')} figures")
