#!/usr/bin/env python3
"""Consulter un article et ses renvois dans le corpus officiel.

Usage :
  python3 art.py CT 167            # article 167 du Code du travail 2026 + articles cités + articles qui le citent
  python3 art.py CSS 108 --seul    # l'article seul
  python3 art.py CCNI 53
  python3 art.py CGI 173           # CGI édition DGID janvier 2025
  python3 art.py CT --cherche "indemnité de logement"   # recherche plein texte

Codes : CT (loi 2026-18, JO 7931), CSS (loi 2026-19, JO 7932), CCNI (2019), CGI (édition DGID 01/2025).
"""
import json, re, sys, os

C = os.environ.get('CORPUS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corpus')
FICHIERS = {'CT': 'code-travail-2026.json', 'CSS': 'code-securite-sociale-2026.json', 'CCNI': 'ccni-2019.json'}


def charger(code):
    if code in FICHIERS:
        d = json.load(open(os.path.join(C, FICHIERS[code])))
        return {k: (v.get('intitule') or '', v['texte']) for k, v in d.items()}
    if code == 'CGI':
        txt = open(os.path.join(C, 'cgi-2025-dgid.txt')).read()
        parts = re.split(r'\n(?=Article \d+(?: bis| ter| quater)?\. )', txt)
        out = {}
        for p in parts:
            m = re.match(r'Article (\d+(?: bis| ter| quater)?)\. ?(.*)', p)
            if m and m.group(1) not in out:
                out[m.group(1)] = (m.group(2).split('\n')[0], p)
        return out
    raise SystemExit('Code inconnu : ' + code)


RENVOI = re.compile(r"articles?\s+((?:\d+(?:\s*(?:,|et|à|au)\s*)?)+)", re.I)


def cites(texte):
    nums = set()
    for m in RENVOI.finditer(texte):
        bloc = m.group(1)
        r = re.findall(r'(\d+)\s*(?:à|au)\s*(\d+)', bloc)
        for a, b in r:
            a, b = int(a), int(b)
            if 0 < b - a < 40:
                nums.update(str(i) for i in range(a, b + 1))
        nums.update(re.findall(r'\d+', bloc))
    return nums


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return
    code = a[0].upper(); d = charger(code)
    if '--cherche' in a:
        q = a[a.index('--cherche') + 1].lower()
        for k, (t, x) in d.items():
            if q in x.lower():
                i = x.lower().index(q)
                print(f"{code} art. {k} ({t}) : …{x[max(0,i-120):i+160]}…".replace('\n', ' '))
        return
    n = a[1]
    if n not in d:
        raise SystemExit(f'{code} art. {n} introuvable')
    t, x = d[n]
    print(f"===== {code} ARTICLE {n}. {t}\n{x}\n")
    if '--seul' in a:
        return
    c = sorted(cites(x) - {n}, key=lambda s: int(re.match(r'\d+', s).group()))
    c = [k for k in c if k in d]
    if c:
        print(f"----- Articles cités par l'art. {n} : {', '.join(c)}")
        for k in c:
            print(f"\n=== {code} art. {k}. {d[k][0]}\n{d[k][1]}")
    inv = [k for k, (tt, xx) in d.items() if k != n and n in cites(xx)]
    if inv:
        print(f"\n----- Articles qui citent l'art. {n} : {', '.join(inv)}")
        for k in inv:
            print(f"\n=== {code} art. {k}. {d[k][0]}\n{d[k][1][:1500]}")


if __name__ == '__main__':
    main()
