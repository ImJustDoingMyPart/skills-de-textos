[English](README.md) · **Español**

# skills-de-textos

Dos skills de Claude Code para escribir sobre tu propio software sin sonar a publicidad ni a modelo.

```console
$ printf 'I built a powerful tool.\n\nWhat do you think?\n' > draft.md
$ python3 posts/scripts/control-posts.py draft.md
```

El script marca la palabra de venta y la pregunta final.

## Por qué existe

Una regla escrita solo en el prompt es fácil de saltear para un modelo. Cada skill acompaña sus reglas de escritura con un script que lee el borrador y señala qué volver a mirar.

| Skill | Para | Controles |
|---|---|---|
| [`posts`](posts/SKILL.md) | Posteos en Reddit, foros y redes, en español o inglés | `control-posts.py` |
| [`textos-de-proyectos`](textos-de-proyectos/SKILL.md) | READMEs, changelogs y notas de release | `panoptico.awk`, `control-readme.py` |

Las instrucciones están en español y algunas reglas son gusto personal (voseo, sin emojis, sin subtítulos en los posts). Cambialas para que suenen a vos. `panoptico.awk` se calibró con prosa en español, así que en inglés solo sirven las columnas de dos puntos y rayas.

## Instalación

```sh
git clone https://github.com/ImJustDoingMyPart/skills-de-textos skills-de-textos
cp -r skills-de-textos/posts skills-de-textos/textos-de-proyectos ~/.claude/skills/
```

Los scripts necesitan Python 3 y awk.

## Licencia

[MIT](LICENSE)
