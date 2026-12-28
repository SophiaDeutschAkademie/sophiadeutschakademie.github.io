#!/usr/bin/env python3
"""없어진 옛 저장소의 주소를 새 주소로 넘기기

  python3 tools/umzug.py           아래 ALT 에 적은 주소마다 넘기는 페이지 <옛 이름>/index.html 을 만들고, 404.html 의 주소 목록을 맞춥니다
  python3 tools/umzug.py --check   만들지 않고 지금 파일이 ALT 와 같은지만 봅니다

SODA-Lehrwerk 로 합치기 전의 저장소는 지워졌지만, 예전에 올린 스레드 글과 카카오톡 · 북마크에는 그 주소가 남아 있습니다.
  · <옛 이름>/ 로 들어오면 넘기는 페이지가 새 주소를 엽니다. 자바스크립트를 쓰지 않는 검색엔진도 새 주소로 따라가게 meta refresh 와 canonical 을 함께 적습니다.
  · 그 아래의 주소(<옛 이름>/무엇.html)와 소문자로 적은 주소는 404.html 이 새 주소로 넘깁니다.
같은 이름의 저장소를 다시 만들어 GitHub Pages 를 켜면 그 저장소가 먼저 나옵니다.
"""
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = 'https://sophiadeutschakademie.github.io'
L = '/SODA-Lehrwerk/'

# (옛 저장소 이름, 새 주소, 새 주소에서 열 화면(# 뒤), 새 자료의 이름, 미리보기 그림)
ALT = [
    ('SODA-Lehrwerk-Grammatik', L + 'grammatik/', '', '독일어 문법 교재 Syntalab | SODA Lehrwerk', 'grammatik'),
    ('SODA-Lehrwerk-Lesetraining', L + 'lesetraining/', '', '독일어 독해 훈련 A1–C1 | SODA Lesetraining', 'lesetraining'),
    ('SODA-Lehrwerk-Hoertraining', L + 'hoertraining/', '', '독일어 듣기 훈련 A1–C1 | SODA Hörtraining', 'hoertraining'),
] + [
    ('SODA-Lehrwerk-Hoertraining-' + n, L + 'hoertraining/', '#/' + n.lower(), '독일어 듣기 훈련 A1–C1 | SODA Hörtraining', 'hoertraining') for n in ('A1', 'A2', 'B1', 'B2', 'C1')
] + [
    ('SODA-VP', L + 'ausdruecke/', '#/verben', '독일어 표현 카드 | SODA Ausdrücke', 'ausdruecke'),
    ('SODA-NVV', L + 'ausdruecke/', '#/nomen', '독일어 표현 카드 | SODA Ausdrücke', 'ausdruecke'),
    ('SODA-PRP', L + 'praepositionen/', '', '독일어 전치사의 모든 것 | SODA Präpositionen', 'praepositionen'),
    ('SODA-ZERTIFIKAT', L, '#modelltest', '독일어 모의고사 | SODA Lehrwerk', 'index'),
]
# 옛 이름 아래의 주소가 새 자리에서 다른 폴더에 있는 것
UNTEN = {'SODA-ZERTIFIKAT': L + 'zertifikat/'}
# 이름은 그대로이고 소문자로 적은 주소만 바로잡는 저장소
KLEIN = ['SODA-Lehrwerk', 'SODA-Goethe', 'SODA-TELC']

SEITE = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<!-- tools/umzug.py 가 만듭니다(직접 고치지 마세요). 없어진 저장소 %(alt)s 의 주소를 새 주소로 넘깁니다 -->
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>%(name)s</title>
<link rel="canonical" href="%(host)s%(neu)s">
<meta property="og:type" content="website">
<meta property="og:title" content="%(name)s">
<meta property="og:url" content="%(host)s%(neu)s">
<meta property="og:image" content="%(host)s%(bild)s">
<script>
/* # 뒤가 있으면 그대로 붙여서 엽니다. 아래의 meta refresh 는 자바스크립트를 쓰지 않는 검색엔진과 브라우저가 읽습니다 */
location.replace('%(neu)s' + location.search + (location.hash.length > 1 ? location.hash : '%(ziel)s'));
document.write('<!--');
</script>
<meta http-equiv="refresh" content="0;url=%(neu)s%(ziel)s"><!-- -->
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#FAFAF8;color:#2E3A55;font:16px/1.7 system-ui,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;text-align:center}a{color:#2E3A55;font-weight:700}@media (prefers-color-scheme:dark){body{background:#14181E}body,a{color:#DDE2F2}}</style>
</head>
<body>
<p>새 주소로 옮겼습니다.<br><a href="%(neu)s%(ziel)s">%(link)s</a></p>
</body>
</html>
'''
ANFANG, ENDE = '/* umzug:begin (tools/umzug.py 가 만듭니다) */', '/* umzug:end */'


def dateien():
    aus = {}
    for alt, neu, ziel, name, bild in ALT:
        img = L + 'assets/og/%s.jpg' % bild
        e = html.escape(name, quote=True)
        aus[alt + '/index.html'] = SEITE % dict(alt=alt, host=HOST, neu=neu, ziel=ziel, name=e, link=e.split(' | ')[0] + ' 열기', bild=img)
    karte = {('/%s/' % a).lower(): UNTEN.get(a, n) for a, n, *_ in ALT}
    karte.update({('/%s/' % k).lower(): '/%s/' % k for k in KLEIN})
    ganz = {('/%s/' % a).lower(): n + z for a, n, z, *_ in ALT}
    text = open(os.path.join(ROOT, '404.html'), encoding='utf-8').read()
    i, j = text.index(ANFANG) + len(ANFANG), text.index(ENDE)
    aus['404.html'] = text[:i] + '\nvar UMZUG = %s,\n    START = %s;\n' % (json.dumps(karte, indent=1).replace('\n}', '}'), json.dumps(ganz, indent=1).replace('\n}', '}')) + text[j:]
    return aus


def main(check):
    anders = []
    for pfad, text in dateien().items():
        voll = os.path.join(ROOT, pfad)
        if not os.path.exists(voll) or open(voll, encoding='utf-8').read() != text:
            anders.append(pfad)
            if not check:
                os.makedirs(os.path.dirname(voll), exist_ok=True)
                open(voll, 'w', encoding='utf-8').write(text)
    print(('다른 파일 %d개: %s' if check else '바꾼 파일 %d개: %s') % (len(anders), ', '.join(anders) or '없음'))
    return 1 if check and anders else 0


if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv[1:]))
