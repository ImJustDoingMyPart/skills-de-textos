---
name: posts
description: Escribir o corregir un posteo sobre un proyecto propio para Reddit, foros o redes, o un comentario o respuesta en uno de esos hilos, en español o en inglés. Usala siempre que pida un post, aunque el borrador vaya solo en el chat.
---

# Posts

Un post cuenta algo que le pasó a su autor con un proyecto. No presenta un producto. La prueba es quién habla: si el párrafo podría estar en la página de descarga de la app, está mal, aunque cada dato sea cierto.

## 1. Partir de sus palabras

El pedido suele traer la historia completa: por qué hizo el proyecto, qué usaba antes, qué le resultó cómodo. Ese es el material. Conservá su orden, sus razones y sus expresiones, y corregí solo lo que impida entender.

**No inventes experiencias, motivos, opiniones ni chistes en primera persona.** Los datos técnicos salen del repo o de la máquina; lo que vivió, sintió o le causó gracia, solo del autor. Si falta el motivo, preguntá una o dos cosas concretas antes de redactar ("¿qué estabas haciendo cuando te cansaste de esto?").

## 2. Elegir una sola cosa para contar

Decidí qué le interesaría a alguien de esa comunidad que nunca va a instalar el proyecto: una decisión, un problema, un cambio de idea. El resto queda en el repo. Las funciones aparecen cuando la historia pasa por ellas. Una lista de funciones va solo si el autor la pide o si el post trata de eso.

## 3. Escribir de cero

- **No uses un post anterior como molde.** Cada uno tiene su estructura, su saludo y su final. Un chiste, un párrafo de límites o un `EDIT:` que sirvieron una vez no son una fórmula.
- **Sin apuro al empezar.** Antes de llegar a lo que hizo, el lector tiene que saber de qué se habla y cómo era la situación. Son dos o tres oraciones de charla, sin anunciar el tema.
- **Cada herramienta que sostiene la historia se explica con palabras muy fáciles,** la primera vez, para alguien que nunca la oyó nombrar: qué problema resuelve y un ejemplo de todos los días. No se explica con otra herramienta ni con un comando ("es un `cd` que se acuerda…" ya pide saber qué es `cd`). Las que aparecen al pasar llevan una aclaración de pocas palabras.
- **Para llegar al proyecto,** la secuencia es qué lo motivó, qué vuelta le encontró y cómo lo usa ahora. Se elige la que mejor quede, se adapta y se alterna entre posts, porque cualquiera repetida siempre se vuelve otro molde:
  - *Motivo:* "eso me dio la excusa para…", "la motivación fue…" / "that gave me the excuse to…". El sustantivo y el verbo pueden cambiar.
  - *La solución:* "La solución que encontré es esta herramienta, que me permite…" / "The solution I found is this tool, which lets me…". Queda mejor en proyectos grandes.
  - *La vuelta:* "La vuelta que le encontré es que X haga esto y Y lo otro" / "The way I found around it was to have X do this and Y do that". Cuenta cómo funciona sin ponerse técnica.
  - *Terminar resolviendo:* "Lo terminé resolviendo con…" / "I ended up solving it with…".
  - *Directo al uso:* "Ahora tipeo…" / "Now I type…". Es la más seca; va si ya hubo contexto suficiente.
- **Tono parejo.** Oraciones de charla, algunas largas y otras no, sin una frase de efecto al final de cada párrafo.
- **En primera persona y en pasado cuando se cuenta algo:** "lo quise tener también ahí", y no "te permite saltar a cualquier carpeta".
- **Los límites se dicen donde vienen al caso,** en una oración, si le cambian algo al que lee.
- **Termina cuando termina la historia,** con el último dato o el enlace. Nunca con una pregunta ni con una invitación a opinar. Si el motivo del post es pedir ayuda, el pedido va al principio.
- **Sin negritas, subtítulos, emojis ni rayas.**
- Voseo en singular y "ustedes" en plural. En inglés, "Hey everyone" alcanza; los apodos regionales quedan en el español.
- El español va solo para comunidades hispanohablantes. Las demás reciben solo el inglés.
- Si se menciona la IA, se hace como lo indique el autor. Si las reglas de la comunidad piden declararla, avisale.

## 4. Sacar las marcas de IA

| Marca | Ejemplo de un borrador rechazado o flojo | Qué hacer |
|---|---|---|
| Eslogan con gracia prestada | "It's a tiny thing, exactly what a lazy guy who never wants to type `/home/...` again needed" | Decir el hecho o borrar |
| Beneficio para el lector | "You type a piece of the name and land in the folder you visit the most" | Contar cómo lo usa él. Explicar una herramienta ajena en segunda persona está bien |
| Anuncio de lanzamiento: "armé / I built" + nombre + "un X que hace Y" | "Lo usé como base y armé z-jump, un mod que agrega `/z` y hace lo mismo con un pedazo del nombre" | Seguir el relato: qué quería, qué cambió y cómo lo usa ahora. El nombre aparece después, donde haga falta para encontrarlo o instalarlo. Cambiar el verbo ("le puse", "le agregué", "hice") no lo arregla: la oración sigue siendo el autor presentando su obra. Vale también para el título |
| Presentar lo que se va a decir | "what I want to tell you about is what I left out, because that list says more about the app than the features do" | Empezar por lo que dejó afuera |
| Frase de cierre redonda | "I stopped trusting any rule that only lives in a prompt" | Terminar en el dato |
| Lista con etiqueta y explicación | "Numbers instead of impressions. I measured…" | Prosa, y solo lo que importe |
| Falsa modestia que elogia | "a detail nobody asked for that I'd put back" | Borrar |
| Pregunta o invitación final | "What else from your terminal do you miss?" | Borrar |

## 5. Controlar antes de mostrar

Guardá el borrador en un archivo (en el directorio temporal, o en `promo/posts/` del proyecto si el autor lo quiere conservar) y corré:

```bash
python3 -I scripts/control-posts.py borrador.md   # la ruta es relativa a la carpeta de esta skill
```

Para avisar si repite posts ya publicados, poné sus rutas en la variable `POSTS_VIEJOS` (patrones separados por `:`).

Lo que dice `ERROR` se corrige siempre. Lo que dice `mirar` se reescribe o se justifica. Que no marque nada no prueba que suene a él, así que después leelo entero y sacá toda oración que serviría igual para otro proyecto.

Entregá el texto listo para copiar y, aparte, qué afirmaciones en primera persona tiene que confirmar.
