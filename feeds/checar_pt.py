#!/usr/bin/env python3
"""Checa se um assunto já saiu na imprensa em português nos últimos dias.

Uso: python3 feeds/checar_pt.py "termo de busca" [dias]

Consulta a busca do Google Notícias (Brasil, PT-BR) e lista as matérias
encontradas. Zero resultados = assunto ainda não coberto em português.
"""
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "Mozilla/5.0 (radar-semanal; leitor RSS pessoal)"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    termo = sys.argv[1]
    dias = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    q = urllib.parse.quote(f"{termo} when:{dias}d")
    url = f"https://news.google.com/rss/search?q={q}&hl=pt-BR&gl=BR&ceid=BR:pt-419"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        itens = ET.fromstring(r.read()).findall("./channel/item")
    print(f'"{termo}" nos últimos {dias} dias: {len(itens)} matérias em português')
    for i in itens[:10]:
        print(f"- {i.findtext('title')} ({i.findtext('pubDate')})")


if __name__ == "__main__":
    main()
