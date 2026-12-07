"""Builds ../index.html from page.html: injects images (assets.json) and fonts (fonts/*.woff2) as data URIs."""
import base64, pathlib
here = pathlib.Path(__file__).parent
def font(file, family, weight):
    b = base64.b64encode((here / "fonts" / file).read_bytes()).decode()
    return f'@font-face{{font-family:"{family}";src:url(data:font/woff2;base64,{b}) format("woff2");font-weight:{weight};font-style:normal;font-display:swap}}\n'
fonts = (font("fraktion.woff2", "PP Fraktion Sans", "200 800")
       + font("supreme-REGULAR.woff2", "Supreme", "400")
       + font("supreme-MEDIUM.woff2", "Supreme", "500")
       + font("supreme-BOLD.woff2", "Supreme", "600 700")
       + font("plexmono-400.woff2", "Plex Mono", "400")
       + font("plexmono-500.woff2", "Plex Mono", "500"))
s = (here / "page.html").read_text()
s = s.replace("/*ASSETS*/{}", (here / "assets.json").read_text()).replace("/* FONTS_SLOT */", fonts)
(here.parent / "index.html").write_text(s)
print("index.html built")
