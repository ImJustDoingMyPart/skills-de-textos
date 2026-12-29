**English** · [Español](README.es.md)

# skills-de-textos

Two Claude Code skills, written in Spanish, for writing about your own software without sounding like an ad or like a model.

```console
$ printf 'I built a powerful tool.\n\nWhat do you think?\n' > draft.md
$ python3 posts/scripts/control-posts.py draft.md
```

The script flags the sales word and the closing question.

## Why

A rule written only in a prompt is easy for a model to skip. Each skill pairs its writing rules with a script that reads the draft and points at what to look at again.

| Skill | For | Checks |
|---|---|---|
| [`posts`](posts/SKILL.md) | Reddit, forums and social posts, in Spanish or English | `control-posts.py` |
| [`textos-de-proyectos`](textos-de-proyectos/SKILL.md) | READMEs, changelogs and release notes | `panoptico.awk`, `control-readme.py` |

The instructions are in Spanish and some rules are personal taste (voseo, no emojis, no headings in posts). Change them to match your voice. `panoptico.awk` was calibrated on Spanish prose, so in English only its colon and dash columns are useful.

## Install

```sh
git clone https://github.com/ImJustDoingMyPart/skills-de-textos skills-de-textos
cp -r skills-de-textos/posts skills-de-textos/textos-de-proyectos ~/.claude/skills/
```

The scripts need Python 3 and awk.

## License

[MIT](LICENSE)
