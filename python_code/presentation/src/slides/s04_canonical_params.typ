#import "../theme.typ": *
#import "../plots/s04_canonical_uv.typ" as p_uv

== Канонические координаты (u, v)

#grid(
  columns: (44%, 54%),
  gutter: 14pt,
  [
    #box(
      width: 100%,
      fill: col-bg-soft,
      stroke: 0.8pt + col-border,
      radius: 4pt,
      inset: 10pt,
      [
        $ u = (R / r_0)^2 >= 0, quad v = (L / r_0)^2 >= 0 $
        $ p_1 = v - 3 u quad ("октупольный момент") $
      ],
    )
    #v(8pt)
    - Октупольный момент линеен по $(u, v)$, а не по $(R, L)$
    - Усреднение в $(R, L)$ уводит оценку с физической линии уровня $p_1$
    - Усреднение в $(u, v)$ точно сохраняет октупольный момент маяка
    - Конус $u >= 0, v >= 0$ исключает нефизичные параметры катушек
  ],
  visual-frame(
    p_uv.render-plot(width: 100%, height: 7.4cm),
    note: [Маяки A и B на одной линии уровня $v - 3u = 1.50$: среднее в $(R, L)$ уходит вверх],
  ),
)
