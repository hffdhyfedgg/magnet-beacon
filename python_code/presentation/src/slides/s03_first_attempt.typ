#import "../theme.typ": *
#import "../plots/s03_catboost_rl_map.typ" as p_map
#import "../plots/s03_catboost_range_band.typ" as p_band

== Первая попытка: покадровая поправка (CatBoost)

// Краткая визуальная схема CatBoost и способа обучения
#align(center)[
  #cetz.canvas(length: 1cm, {
    import cetz.draw: *
    let bx(x0, y0, x1, y1, title, sub, fillc, strokec) = {
      rect((x0, y0), (x1, y1), fill: fillc, stroke: 1.3pt + strokec, radius: 0.15)
      content(((x0 + x1) / 2, (y0 + y1) / 2 + 0.22), text(size: 10.5pt, weight: "bold", fill: col-navy)[#title])
      content(((x0 + x1) / 2, (y0 + y1) / 2 - 0.24), text(size: 9pt, fill: col-muted)[#sub])
    }
    bx(0.0, 0.0, 4.6, 1.25, [1 кадр поля], [абсолютные $B_x, B_y$ и $r_"dip"$], rgb("#EFF6FF"), col-ml-on)
    line((4.6, 0.625), (5.5, 0.625), mark: (end: ">"), stroke: 1.2pt + col-muted)
    bx(5.5, 0.0, 11.4, 1.25, [CatBoost (ансамбль деревьев)], [обучение по кадрам с потерями MSE], rgb("#FEF3C7"), col-warn-fg)
    line((11.4, 0.625), (12.3, 0.625), mark: (end: ">"), stroke: 1.2pt + col-muted)
    bx(12.3, 0.0, 16.5, 1.25, [Поправка $Delta r_t$], [$hat(r)_t = r_"dip" + Delta r_t$], rgb("#FFF7ED"), col-dipole)
    line((16.5, 0.625), (17.4, 0.625), mark: (end: ">"), stroke: 1.2pt + col-dipole)
    bx(17.4, 0.0, 23.8, 1.25, [Почему провалилась], [утечка масштаба + нет отката], rgb("#FEE2E2"), rgb("#DC2626"))
  })
]

#v(4pt)
#grid(
  columns: (49%, 49%),
  gutter: 12pt,
  visual-frame(
    p_map.render-plot(width: 9.2cm, height: 5.0cm),
    note: [Карта $(R, L)$ при $B_0 = "const"$: красный — CatBoost хуже диполя],
  ),
  visual-frame(
    p_band.render-plot(width: 10.4cm, height: 5.0cm),
    note: [Коридоры p10–p90 и медиана по дальности ($B_0 = "const"$)],
  ),
)

#v(4pt)
#let st = p_map.summary()
#grid(
  columns: (37%, 61%),
  gutter: 14pt,
  kpi-box(
    [#str(st.degraded_pct)%],
    [области $(R, L)$: CatBoost хуже диполя (до #str(st.worst_ratio)×)],
    accent: rgb("#DC2626"),
  ),
  [
    - Работает лишь в узком островке вокруг обучающего маяка и до 1.5 м
    - При смене $(R, L)$ или экстраполяции по дальности деревья портят диполь без отката
  ],
)
