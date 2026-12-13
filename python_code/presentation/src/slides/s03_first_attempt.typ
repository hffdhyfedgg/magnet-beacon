#import "../theme.typ": *
#import "../plots/s03_legacy_distance_bins.typ" as p_bins
#import "../plots/s03_legacy_error_dist.typ" as p_dist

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
    bx(17.4, 0.0, 22.8, 1.25, [Почему провалилась], [утечка размера + сглаживание шума], rgb("#FEE2E2"), rgb("#DC2626"))
  })
]

#v(4pt)
#grid(
  columns: (48%, 48%),
  gutter: 14pt,
  visual-frame(
    p_bins.render-plot(width: 100%, height: 4.9cm),
    note: [Ошибка по дистанциям: без шума поправка ухудшает ответ],
  ),
  visual-frame(
    p_dist.render-plot(width: 100%, height: 4.9cm),
    note: [Распределение ошибок: выигрыш только за счёт подавления шума],
  ),
)

#v(2pt)
#grid(
  columns: (36%, 62%),
  gutter: 14pt,
  kpi-box([#tbd("прогон CatBoost")], "ухудшение точности на бесшумных данных", accent: col-dipole),
  [
    - На бесшумных данных поправка портила точную физику
    - На новом маяке модель теряла точность из-за утечки масштаба в признаках
  ],
)
