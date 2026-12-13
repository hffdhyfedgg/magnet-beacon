#import "../theme.typ": *
#import "../plots/s06_uncertainty_by_mode.typ" as p_s06

== Интеграция с физикой и плавный откат к диполю

#grid(
  columns: (47%, 51%),
  gutter: 14pt,
  [
    #box(
      width: 100%,
      fill: col-bg-soft,
      stroke: (left: 4pt + col-warn-fg, rest: 0.7pt + col-border),
      radius: 4pt,
      inset: (x: 8pt, y: 5pt),
      [
        #text(size: 11.5pt, weight: "bold", fill: col-navy)[Смешивание с диполем по неуверенности $sigma^2$:]
        $ w = "clip"((sigma_0^2 - sigma^2) / (sigma_0^2 + sigma^2), 0, 1), quad p_"eff" = w dot mu $
      ],
    )
    #v(2pt)
    #visual-frame(
      diagram-dot("../../diagrams/safety.dot", height: 8.3cm),
    )
  ],
  [
    #visual-frame(
      p_s06.render-plot(width: 100%, height: 6.2cm),
      note: [Веса доверия $w_1, w_2$ и общая уверенность по 5 типам траекторий],
    )
    #v(4pt)
    #grid(
      columns: (32%, 32%, 32%),
      gutter: 6pt,
      kpi-box("2.68 мс", "весь шаг (374 Гц)", accent: col-ml-on),
      kpi-box("0.65 мс", "инференс сети", accent: col-ml-off),
      kpi-box("100%", "сходимость МНК", accent: col-oracle),
    )
  ],
)
