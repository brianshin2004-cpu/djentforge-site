#!/usr/bin/env python3
"""Builds the two home pages from the bilingual source home.src.html.

Run after every change to home.src.html:  python3 scripts/build-home.py

  index.html     English only (lang="en")
  ko/index.html  Korean only (lang="ko"), asset paths one folder up

Each page keeps only its own language, so search engines see two different
pages instead of two copies of the same bilingual page.
"""
import os
import re

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
U = 'https://brianshin2004-cpu.github.io/djentforge-site/'
src = open(os.path.join(root, 'home.src.html'), encoding='utf-8').read()


def strip_lang(s, drop):
    """Remove every <span lang=drop> / <i lang=drop> element, nested tags included."""
    open_re = re.compile(r'<(span|i) lang="%s"[^>]*>' % drop)
    while True:
        m = open_re.search(s)
        if not m:
            return s
        tag = m.group(1)
        tok = re.compile(r'<%s[\s>]|</%s>' % (tag, tag))
        depth, pos = 1, m.end()
        while depth:
            t = tok.search(s, pos)
            if t is None:
                raise SystemExit('unbalanced <%s> after offset %d' % (tag, m.start()))
            depth += -1 if t.group(0).startswith('</') else 1
            pos = t.end()
        s = s[:m.start()] + s[pos:]


def common(s):
    # the source carries a noindex line; the published pages must not
    s = re.sub(r'<meta name="robots" content="noindex">[^\n]*\n', '', s, count=1)
    return s


def sub1(pattern, repl, s):
    out, n = re.subn(pattern, repl, s, count=1)
    if n != 1:
        raise SystemExit('pattern not found: %s' % pattern)
    return out


def rep1(old, new, s):
    if old not in s:
        raise SystemExit('text not found: %s' % old)
    return s.replace(old, new, 1)


# ---- English page (site root)
en = common(src)
en = strip_lang(en, 'ko')
en = rep1('<html lang="en" data-lang="en">', '<html lang="en" data-lang="en" data-default="en">', en)
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(en)
print('wrote index.html')

# ---- Korean page
ko = common(src)
ko = strip_lang(ko, 'en')
ko = rep1('<html lang="en" data-lang="en">', '<html lang="ko" data-lang="ko" data-default="ko">', ko)
ko = sub1(r'<title>.*?</title>', '<title>DjentForge — 무료 젠트 기타 앰프 플러그인 (Mac · Windows VST3 · AU)</title>', ko)
ko = sub1(r'<meta name="description" content="[^"]*">',
          '<meta name="description" content="DjentForge는 젠트·모던 메탈을 위한 기타 앰프 플러그인입니다. 노이즈 게이트, 페달, 3가지 앰프 엔진, 실측 V30 4x12 캐비닛, 듀얼 IR 로더, 이펙트. Mac용 VST3 · AU · 단독 실행, Windows용 VST3 · 단독 실행. 베타 테스트는 2026년 12월 27일까지 무료.">', ko)
ko = sub1(r'<meta property="og:description" content="[^"]*">',
          '<meta property="og:description" content="게이트, 페달, 3가지 앰프 엔진, 실측 V30 4x12 캐비닛, 듀얼 IR 로더, 이펙트를 한 플러그인에. Mac·Windows용 VST3 · AU · 단독 실행. 12월 27일까지 무료 베타.">', ko)
ko = rep1(f'<meta property="og:url" content="{U}">', f'<meta property="og:url" content="{U}ko/">', ko)
ko = rep1(f'<link rel="canonical" href="{U}">', f'<link rel="canonical" href="{U}ko/">', ko)
ko = rep1('<meta property="og:title" content="DjentForge — Free Djent Amp Sim Plugin for Mac &amp; Windows">',
          '<meta property="og:title" content="DjentForge — 무료 젠트 기타 앰프 플러그인">', ko)
# language link points back to the English page
ko = rep1('<a class="lang" id="langBtn" href="ko/" hreflang="ko">한국어</a>',
          '<a class="lang" id="langBtn" href="../" hreflang="en">EN</a>', ko)
# footer language links (were resolving to ko/ko/, ko/ja/ and ko/ko/notes/)
ko = rep1('<a href="">English</a>', '<a href="../">English</a>', ko)
ko = rep1('<a href="ko/">한국어</a>', '<a href="./">한국어</a>', ko)
ko = rep1('<a href="ja/">日本語</a>', '<a href="../ja/">日本語</a>', ko)
ko = rep1('<a href="ko/notes/', '<a href="@@KONOTES@@', ko)
ko = ko.replace('<a href="ko/notes/', '<a href="@@KONOTES@@')  # every Korean note link, not just the first
# assets and English notes are one folder up
for a in ('src="assets/', 'href="assets/', 'href="styles.css', 'src="main.js', 'href="downloads/', 'href="notes/'):
    ko = ko.replace(a, a.replace('="', '="../'))
ko = ko.replace('@@KONOTES@@', 'notes/')
os.makedirs(os.path.join(root, 'ko'), exist_ok=True)
open(os.path.join(root, 'ko', 'index.html'), 'w', encoding='utf-8').write(ko)
print('wrote ko/index.html')
