#!/usr/bin/env python3
"""Compara README.md (inglés) con README.es.md y avisa lo que se desfasó entre los dos idiomas.

Uso: control-readme.py CARPETA_DEL_REPO [...]     Sale con 1 si hay avisos.

Compara lo que tiene que ser igual en las dos lenguas: niveles de los títulos, comandos (sin
comentarios), filas de cada tabla, ítems de lista por apartado y destinos de los enlaces. No mide si
la traducción dice lo mismo. También avisa de emojis en títulos.
"""
import re
import sys
from pathlib import Path

EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]")
COMANDOS = {"sh", "bash", "console", "shell"}


def leer(ruta):
    d = {"titulos": [], "comandos": [], "tablas": [], "listas": [0], "enlaces": set()}
    codigo = None
    en_tabla = False
    prosa = []
    for n in ruta.read_text(encoding="utf-8").splitlines():
        cerca = re.match(r"\s*```(\w*)", n)
        if cerca:
            codigo = None if codigo is not None else cerca.group(1)
            continue
        if codigo is not None:
            orden = re.sub(r"(^|\s+)#.*$", "", n).strip()
            orden = re.sub(r"<[^>]+>", "<…>", orden)  # <user> y <usuario> son lo mismo
            if codigo in COMANDOS and orden:
                d["comandos"].append(orden)
            continue
        titulo = re.match(r"(#{1,6}) (.+)", n)
        if titulo:
            d["titulos"].append((len(titulo.group(1)), titulo.group(2)))
            d["listas"].append(0)
        if n.startswith("|"):
            if en_tabla:
                d["tablas"][-1] += 1
            else:
                d["tablas"].append(1)
        en_tabla = n.startswith("|")
        if re.match(r"\s*([-*+]|\d+\.) ", n):
            d["listas"][-1] += 1
        prosa.append(n)
    for destino in re.findall(r"\]\(([^)\s]+)\)", "\n".join(prosa)):
        if "img.shields.io" in destino:  # el texto de la insignia va en la dirección y se traduce
            continue
        # anclas y archivos traducidos cambian de nombre entre idiomas
        if not destino.startswith("#"):
            d["enlaces"].add(re.sub(r"\.es\.md", ".md", destino.split("#")[0]))
    d["enlaces"].discard("README.md")
    return d


def revisar(repo):
    en, es = repo / "README.md", repo / "README.es.md"
    faltan = [r.name for r in (en, es) if not r.exists()]
    if faltan:
        return [f"falta {', '.join(faltan)}"]
    a, b = leer(en), leer(es)
    avisos = []
    if [t[0] for t in a["titulos"]] != [t[0] for t in b["titulos"]]:
        avisos.append(f"títulos distintos: {len(a['titulos'])} en inglés, {len(b['titulos'])} en español")
    elif a["listas"] != b["listas"]:
        i = next(i for i, (x, y) in enumerate(zip(a["listas"], b["listas"])) if x != y)
        lugar = b["titulos"][i - 1][1] if i else "el comienzo"
        avisos.append(f"ítems de lista en «{lugar}»: {a['listas'][i]} en inglés, {b['listas'][i]} en español")
    if a["tablas"] != b["tablas"]:
        avisos.append(f"filas por tabla: {a['tablas']} en inglés, {b['tablas']} en español")
    for nombre, x, y in (("inglés", a, b), ("español", b, a)):
        solo = [c for c in x["comandos"] if c not in y["comandos"]]
        if solo:
            avisos.append(f"comandos solo en {nombre}: {solo}")
        if x["enlaces"] - y["enlaces"]:
            avisos.append(f"enlaces solo en {nombre}: {sorted(x['enlaces'] - y['enlaces'])}")
        avisos += [f"emoji en título ({nombre}): {t}" for _, t in x["titulos"] if EMOJI.search(t)]
    return avisos


mal = False
for arg in sys.argv[1:] or ["."]:
    repo = Path(arg).expanduser().resolve()
    avisos = revisar(repo)
    mal |= bool(avisos)
    print(f"{repo.name}: " + ("sin diferencias" if not avisos else ""))
    for a in avisos:
        print(f"  - {a}")
sys.exit(mal)
