---
name: textos-de-proyectos
description: Reglas para READMEs, CHANGELOGs, notas de release y descripciones de proyectos de software, en español o en inglés. Usala antes de escribir o editar cualquiera de esos textos. Para posts en foros o redes va posts.
---

# Textos sobre los proyectos

Rige para la documentación de los proyectos. Los posts tienen su propia skill, `posts`. Las construcciones con cupo son válidas de a una y el problema es la densidad, que delata plantilla.

## Reglas generales

- **Raya y dos puntos con moderación.** Como mucho un inciso con raya por párrafo, y para aclaraciones o datos accesorios, paréntesis o comas. Ninguna raya huérfana antes del punto. Dos puntos a lo sumo una vez por párrafo de prosa y solo ante una consecuencia, definición o enumeración anunciada; ante la duda, punto seguido. Las listas de referencia (`opción: qué hace`) no cuentan. En inglés vale lo mismo para el em dash.
- **Antítesis binaria dosificada.** "No X, sino Y", "no es X; es Y" y el remate "cláusula A: cláusula B" van a lo sumo una o dos veces por apartado. Si aparece una tercera, se reescribe como declarativa directa, concesiva ("aunque X, Y") o inversión. El cupo se cuenta por apartado, mirando los párrafos vecinos.
- **Muletillas, cupo cero.** "Cabe destacar/señalar", "es importante mencionar", "resulta interesante", "vale la pena", "sin lugar a dudas", "en conclusión", "en definitiva", "en este sentido", "por ende", "de igual manera" y sus equivalentes en inglés ("it's worth noting", "importantly", "in conclusion", "ultimately", "seamlessly"). Se borra la muletilla y queda la afirmación sola.
- **Los bordes del párrafo.** La primera oración abre el tema sin adelantar la conclusión ("lo importante es…", "la clave está en…"). La última termina en un dato, una cifra, un nombre o un comando, no en un epigrama de dos miembros parejos ni en un remate de efecto. Cero párrafos que anuncian el índice del documento.
- **Arrancar por lo que hace.** Un README abre con quién lo usa y qué hace, con un ejemplo concreto, y deja la arquitectura para después. Sujetos concretos (el programa, el usuario, el módulo) antes que nominalizaciones ("la gestión", "el despliegue").
- **El documento público no narra el proceso.** README y publicaciones describen lo que hay. Los intentos descartados, el estado de avance, las búsquedas sin resultado y los detalles de cómo se llegó a algo van en las notas del proyecto; el CHANGELOG dice qué cambió para quien lo usa, no cómo se trabajó. Tampoco se explica la propia arquitectura del texto ("esta sección existe porque…").
- **Sin aclaraciones obvias.** Sale la oración que deslinda algo que ningún lector confundiría. Test: si al borrarla nadie sacaría la conclusión equivocada, sobra.
- **Describe, no promociona.** Cada oración dice qué hace el proyecto o cómo se usa. Sale la que le cuenta al lector lo bien que lo va a pasar, el eslogan y la frase de efecto al final del párrafo.
- **Comparaciones con hechos, no con veredictos.** Al comparar con otros proyectos (`RELACIONADOS.md`, posts), se dice qué hace cada uno con datos verificables; nada de remates sobre lo que el otro no hace ni vocabulario de reproche.
- **Cada cifra sale de una medición.** Tiempos, consumo de memoria, tamaños o versiones que aparecen en un documento o una publicación salen de una medición anotada (`MEDIDAS.md` o equivalente) o de consultar la máquina. Nada de flags, paquetes o rutas supuestas. Lo que no está verificado no entra.
- **Tiradas cortas.** Una publicación o documento largo se escribe por apartado (`##`), de 400 a 800 palabras por vez, con el esqueleto y los datos fijados antes de la prosa.
- **Control mecánico.** Tras escribir o editar prosa larga (un README, un post), se corre `awk -f scripts/panoptico.awk archivo.md`, que cuenta por apartado dos puntos, rayas, antítesis, muletillas, conectores, codas, cierres simétricos y aperturas que tasan, y marca con `←` lo que pasa el cupo. Es una alerta para mirar el párrafo, no una condena: está calibrado para prosa académica en español y en inglés solo sirven las columnas de raya y dos puntos.

## READMEs

Un README responde qué es el proyecto, por qué existe, cómo se usa y a quién no le sirve. Las reglas de arriba valen enteras para la prosa.

### Orden

1. Nombre y selector de idioma (`**English** · [Español](README.es.md)`).
2. Una oración que dice qué es, de menos de 120 caracteres e igual a la descripción del repo en GitHub.
3. Estado, solo si cambia la decisión de usarlo (sin mantenimiento, en prueba, atado a mi equipo).
4. Captura, video o ejemplo mínimo de uso.
5. **Por qué existe:** el problema, qué hacían las alternativas, qué hace distinto este proyecto y a quién no le sirve.
6. Qué hace, instalación, uso, límites y licencia.

| Tipo | Ejemplos | Qué cambia |
|---|---|---|
| Aplicación | escritorio, web o móvil | Captura arriba, requisitos antes de instalar. La referencia larga (cada opción, cada pantalla) va en `docs/` |
| Herramienta chica | un script, un plugin | Entra en una pantalla. El ejemplo va antes que la explicación y las secciones que no aportan se omiten |
| Infraestructura | un homelab, una configuración | Diagrama, decisiones, descartes con su razón y qué hay que adaptar |

### Idiomas

`README.md` va en inglés y `README.es.md` en español. Un repo privado puede quedar solo en español. Cada idioma se escribe como lo diría el autor en esa lengua, sin calcar la sintaxis del otro, y los dos se editan en el mismo commit. Al terminar, `python3 scripts/control-readme.py CARPETA_DEL_REPO` (ruta relativa a la carpeta de esta skill) tiene que decir "sin diferencias".

### Mostrar el aporte

- **Cada mérito va con el hecho que lo sostiene**, y con su costo si lo tiene: "el APK no pide permiso de internet", "cada panel mide lo que tiene adentro". Si no hay hecho, el mérito no entra.
- **Una afirmación tajante y comprobable vale** ("es el único que…", "no encontré otra que…"). Suavizarla la vuelve genérica.
- **Los motivos salen del autor:** las notas del proyecto, la especificación o lo que haya dicho. Si no están escritos, se le preguntan.

### Forma

- **Títulos sin emojis**, en minúscula salvo la primera palabra. Los emojis quedan en tablas o avisos donde ayuden a distinguir una fila de otra.
- **La negrita al abrir un ítem nombra una cosa** que el lector busca ("**Dock**", "**Red**"), nunca un beneficio ("**Rápido:**").
- Lo comparable va en tabla y lo secundario en `<details>` o en `docs/`. Badges, solo de lo que el proyecto usa hoy y en una fila.
- Primera persona y frases llanas.

### Marcas de IA

Son indicios y pesan juntas, no de a una. Fuente: [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), que se actualiza; conviene releerla de vez en cuando.

| Marca | Qué va en su lugar |
|---|---|
| "ofrece", "cuenta con", "funciona como", "serves as", "features", "boasts" | "es", "tiene", "hace" |
| Cola que comenta la oración: "garantizando…", "permitiendo…", "ensuring…", "highlighting…" | Punto, o el dato concreto |
| Tríos de adjetivos o de frases cortas | Los que hagan falta, que suelen ser uno o dos |
| "Y en lugar de X", "Y rather than X" | Decir Y. Entra en el cupo de antítesis |
| Sinónimos para no repetir el nombre de una cosa | El mismo nombre siempre |
