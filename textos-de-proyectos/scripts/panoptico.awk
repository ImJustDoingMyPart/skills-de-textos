# Contador panóptico: dos puntos, rayas, antítesis, muletillas y cierres por apartado.
# Uso:  awk -f panoptico.awk archivo.md
# Imprime solo los párrafos con ocurrencias y un resumen por apartado (## …).
# Columnas: dospuntos · raya · no-sino · muletilla (veto) · conector (solo informa)
#           coda (regla 10) · cierre (regla 11a) · apertura (regla 11b)
#           relat y x-mil (regla 17): quien/es + el/la/los/las/al/del que, fuera de comillas.
#           Alerta por apartado: más de 6 por mil con al menos 5 apariciones.

BEGIN { RS = ""; FS = "\n"; sec = "(sin apartado)" }

# encabezados: abren apartado y no se cuentan
/^#+ / { h = $1; sub(/^#+ +/, "", h); sec = h; if (!(sec in orden)) { orden[sec] = ++k; nombre[k] = sec }; next }

# resumen, palabras clave, notas al pie, callouts de revisión: fuera del conteo
/^\*\*/ || /^\[\^/ || /^>/ { next }

{
  if (!(sec in orden)) { orden[sec] = ++k; nombre[k] = sec }
  t = $0
  gsub(/\n/, " ", t); gsub(/==/, "", t); gsub(/\[\^[0-9]*\]/, "", t)
  np = split(t, W, " ")
  if (np < 25) next
  par[sec]++

  # regla 17 — densidad de relativos (las citas textuales no cuentan)
  q = tolower(t)
  gsub(/"[^"]*"|“[^”]*”|«[^»]*»/, " . ", q)
  gsub(/[^[:alpha:] ]/, " . ", q)
  nq = split(q, Q, " "); rl = 0
  for (j = 1; j <= nq; j++)
    if (Q[j] == "quien" || Q[j] == "quienes" || (Q[j] == "que" && j > 1 && Q[j-1] ~ /^(el|la|los|las|al|del)$/)) rl++
  pal[sec] += np; re[sec] += rl
  l = tolower(t)

  c = gsub(/:/, "", t)                                                    # regla 1
  r = gsub(/—/, "", t)                                                    # regla 1
  a = gsub(/no [[:alpha:]áéíóúñ ,]{0,40}sino/, "", l)                     # regla 2

  # regla 9a — veto, cupo cero
  m = gsub(/cabe (destacar|señalar|mencionar|aclarar que)|es importante (destacar|señalar|mencionar|notar)|resulta (pertinente|interesante)|vale la pena mencionar|sin (lugar a )?dudas?( alguna)?|no cabe duda de que|en (conclusión|definitiva|suma|este sentido|última instancia)|por (consiguiente|ende)|de igual (manera|forma)/, "", l)

  # regla 9b — conectores del autor: sin cupo, la repetición la mide bisagras.py
  x = gsub(/asimismo|no obstante|por supuesto|con todo|es decir|en efecto|en adición|en función de ello|en paralelo|entretanto/, "", l)

  # regla 10 — coda de reproche
  d = gsub(/y (ninguna|ningún|nadie|nunca)|sin que (nadie|ning(una|ún))|ni antes, ni|(hasta (hoy|ahora)|todavía) no|no rinde cuentas|absuelv|reproch|(la|una|su|de|por|con) omisi|nadie (tomó|hizo|votó|discutió|decidió|se ocupó)|ningun[ao] (instancia|autoridad|organismo|funcionario)|el fondo del asunto|decisión de no hacer/, "", l)

  # --- regla 11a — cierre bimembre equilibrado -----------------------------
  u = t
  gsub(/\. /, ".\x01", u); gsub(/\? /, "?\x01", u); gsub(/! /, "!\x01", u)
  n = split(u, S, "\x01"); ult = S[n]
  # el cierre plano (dato, fecha, nombre propio, cita textual) es el que se busca: no cuenta
  plano = (ult ~ /[0-9]/ || ult ~ /[«"“”]/ || ult ~ / [A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}/)
  L = split(ult, U, " "); ci = 0
  if (!plano && L >= 6 && L <= 32) {
    v = ult
    sep = gsub(/, y | y |; | pero |, del otro| en cambio,/, "\x01", v)
    if (sep == 1) {
      split(v, M, "\x01"); a1 = split(M[1], X, " "); a2 = split(M[2], Y, " ")
      if (a1 >= 3 && a2 >= 3 && a1 / a2 >= 0.45 && a1 / a2 <= 2.2) ci = 1
    }
  }

  # --- regla 11b — apertura que anticipa la conclusión ---------------------
  lp = tolower(S[1]); ap = 0
  if (lp ~ /^lo (interesante|importante|decisivo|distintivo|nuevo|llamativo|notable|significativo|central|curioso|sugestivo) (es|era|fue)/) ap = 1
  if (lp ~ /no (es|era|fue) (neutral|casual|inocente|menor|accidental|un detalle|un accidente)/) ap = 1
  if (lp ~ /importa tanto como/) ap = 1
  if (lp ~ /^(queda|quedaba) por /) ap = 1
  if (lp ~ /tiene [[:alpha:]áéíóúñ]+ y tiene /) ap = 1
  if (lp ~ /^lo que (importa|interesa|cuenta|sigue) /) ap = 1
  if (lp ~ /^(la|el) (clave|novedad|diferencia|apuesta|punto) (es|está|reside)/) ap = 1

  dp[sec] += c; ry[sec] += r; ns[sec] += a; mu[sec] += m; cn[sec] += x
  cd[sec] += d; cr[sec] += ci; ab[sec] += ap

  if (c || r || a || m || x || d || ci || ap || rl >= 4)
    printf "¶%02d  dosp:%d raya:%d no-sino:%d muletilla:%d conector:%d coda:%d cierre:%d apertura:%d relat:%d | %.52s…\n",
           NR, c, r, a, m, x, d, ci, ap, rl, $1
}

END {
  printf "\n%-38s %4s %5s %5s %8s %6s %9s %5s %6s %9s %6s %6s\n",
         "apartado", "¶", "dosp", "raya", "no-sino", "mulet", "conector", "coda", "cierre", "apertura", "relat", "x-mil"
  for (i = 1; i <= k; i++) {
    s = nombre[i]
    if (!par[s]) continue
    dens = pal[s] ? re[s] * 1000 / pal[s] : 0
    marca = (mu[s] ? "  ← muletilla (cupo 0)" : "") (ns[s] > 2 ? "  ← no-sino" : "") \
            (cd[s] > 1 ? "  ← coda" : "") (cr[s] > 1 ? "  ← cierre" : "") \
            (dens > 6 && re[s] >= 5 ? "  ← relativos (quien / el que)" : "")
    printf "%-38.38s %4d %5d %5d %8d %6d %9d %5d %6d %9d %6d %6.1f%s\n",
           s, par[s], dp[s], ry[s], ns[s], mu[s], cn[s], cd[s], cr[s], ab[s], re[s], dens, marca
  }
}
