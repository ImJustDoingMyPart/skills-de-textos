#!/usr/bin/env python3
"""Control de posts para foros y redes (skill `posts`).

Uso: control-posts.py borrador.md [...]      sale con 1 si hay algún ERROR
ERROR se corrige siempre; "mirar" es una alerta. Compara con los posts ya guardados para detectar que se reutilizó un molde.
"""
import glob
import os
import re
import sys

HOME = os.path.expanduser("~")
# Posts ya publicados contra los que se compara: patrones separados por ":" en la variable POSTS_VIEJOS.
VIEJOS = [os.path.expanduser(g) for g in os.environ.get("POSTS_VIEJOS", "promo/posts/*.md").split(":")]

ERRORES = [
    (r"—", "raya"),
    (r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "emoji"),
    (r"(?m)^#{1,6}\s", "subtítulo"),
    (r"\*\*[^*\n]+\*\*", "negrita"),
    (r"(?i)\b(happy to (hear|answer)|would love (to hear|your)|let me know|feedback (is )?(welcome|appreciated)|thanks for reading|hope (this|it) helps|gracias por leer|me encantaría (leer|saber)|los leo|cuéntenme|déjenme saber|espero que (les|te) sirva)\b", "cierre de invitación"),
    (r"(?i)\b(game.?changer|seamless(ly)?|effortless(ly)?|powerful|blazing(ly)?|supercharge\w*|say goodbye|must.have|all.in.one|potente|sin esfuerzo|revolucion\w+|imperdible|todo en un solo lugar|decile adiós)\b", "vocabulario de venta"),
]
ALERTAS = [
    (r"(?i)\b(exactly what|just what|justo lo que|exactamente lo que)\b", "eslogan"),
    (r"(?i)\b(nobody asked for|que nadie pidió|says more about|dice más (de|sobre)|the other half of|la otra mitad de|more than a demo|keeps? \w+( \w+)? honest)\b", "frase de efecto"),
    (r"(?i)(what I want to (tell|show) you|here'?s the thing|the best part|lo mejor (es|de todo)|lo que quiero contarles|first, what it is|primero, qué es)", "anuncia lo que va a decir"),
    (r"(?i)\b(isn't|is not|wasn't|not) (just |only )?[^.,;\n]{3,40}[,;] (it's|but|it was)\b|\bno (es|era|fue) (solo )?[^.,;\n]{3,40}[,;] (es|sino|era)\b", "no X, sino Y"),
    (r"(?i)\b(and nothing else|and that's it|y nada más|and for nothing else)\b", "remate"),
    (r"(?i)\b(I(?:'ve| have)? (?:just )?(?:built|made|created|wrote|developed)|(?:me )?(?:armé|creé|desarrollé|hice)) [^.\n]{0,50}(, (?:an?|the|un|una)\b|\b(?:that|which|que)\b)", "anuncio de lanzamiento"),
    (r"(?im)^\W*(?:título|title)?\W*[^\n]{0,60}\b(I built|I made|armé|creé)\b[^\n]{0,80}$(?=\n)", "título de lanzamiento"),
    (r"(?i)\b(tiny|small one|algo chiquito|muy poca cosa)\b", "modestia de presentación"),
    (r"(?i)(not looking for (users|testers)|no (busco|estoy buscando) (usuarios|testers))", "fórmula gastada"),
]


def palabras(t):
    return re.findall(r"[a-záéíóúñü0-9']+", re.sub(r"https?://\S+", " ", t.lower()))


def cuerpo(texto):
    """Sin bloques de código, código en línea ni frontmatter."""
    texto = re.sub(r"(?s)\A---\n.*?\n---\n", "", texto)
    return re.sub(r"`[^`\n]*`", "`c`", re.sub(r"(?s)```.*?```", "", texto))


def revisar(ruta, texto=None):
    if texto is None:
        with open(ruta, encoding="utf-8") as f:
            texto = f.read()
    t, err, mirar = cuerpo(texto), [], []
    for lista, destino in ((ERRORES, err), (ALERTAS, mirar)):
        for patron, que in lista:
            for h in list(re.finditer(patron, t))[:3]:
                frag = t[max(0, h.start() - 25):h.end() + 25].replace("\n", " ").strip()
                destino.append(f"{que}: «{frag}»")
    pars = [p.strip() for p in re.split(r"\n\s*\n", t) if p.strip()]
    prosa = [p for p in pars if len(palabras(p)) >= 4]
    if prosa and re.search(r"\?[\s\"')]*$", prosa[-1]):
        err.append(f"termina en pregunta: «{prosa[-1][-70:]}»")
    elif any("?" in p for p in prosa[-2:]) and len(prosa) > 2:
        mirar.append("pregunta en los dos últimos párrafos")
    etiq = re.findall(r"(?m)^\s*[-*]\s+([^.\n:]{3,60})[.:]\s+\S", t)
    if len(etiq) >= 3:
        mirar.append(f"lista de etiqueta y explicación ({len(etiq)} ítems): «{etiq[0]}»")
    tu = re.findall(r"(?:(?<=[.!?]\s)|^)(You(?:'ll| can)? \w+|Escribís|Podés|Te (?:permite|deja))", t, re.M)
    if len(tu) >= 2:
        mirar.append(f"le explica beneficios al lector ({len(tu)} oraciones que arrancan en segunda persona)")
    # molde: siete palabras seguidas iguales a las de un post guardado
    w, n = palabras(t), 7
    mio = {tuple(w[i:i + n]): i for i in range(len(w) - n + 1)}
    propio = os.path.realpath(ruta) if ruta else ""
    for p in sorted(f for g in VIEJOS for f in glob.glob(g)):
        if os.path.realpath(p) == propio or os.path.dirname(os.path.realpath(p)) == os.path.dirname(propio):
            continue
        with open(p, encoding="utf-8") as f:
            v = palabras(f.read())
        com = sorted(mio[g] for g in {tuple(v[i:i + n]) for i in range(len(v) - n + 1)} & set(mio))
        if com:
            mirar.append(f"repite {p.replace(HOME, '~')} ({len(com)} tramos): «{' '.join(w[com[0]:com[0] + n])}»")
    return err, mirar


def main():
    mal = False
    for ruta in sys.argv[1:]:
        err, mirar = revisar(ruta)
        mal |= bool(err)
        print(f"{ruta}: {len(err)} errores, {len(mirar)} para mirar")
        print("\n".join([f"  ERROR {e}" for e in err] + [f"  mirar {m}" for m in mirar]) or "  sin hallazgos")
    sys.exit(mal)


if __name__ == "__main__":
    main()
