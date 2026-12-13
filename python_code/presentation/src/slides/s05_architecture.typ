#import "../theme.typ": *

== Архитектура калибратора: DeepSets + Attention

// Нативная схема архитектуры нейросети (чёткая и читаемая без речи)
#align(center)[
  #cetz.canvas(length: 1cm, {
    import cetz.draw: *
    let block-box(x0, y0, x1, y1, title, l1, l2, fillc, strokec) = {
      rect((x0, y0), (x1, y1), fill: fillc, stroke: 1.5pt + strokec, radius: 0.18)
      let cx = (x0 + x1) / 2
      content((cx, y1 - 0.42), text(size: 10.5pt, weight: "bold", fill: col-navy)[#title])
      content((cx, (y0 + y1) / 2 - 0.05), text(size: 9.2pt, fill: col-true)[#l1])
      content((cx, y0 + 0.35), text(size: 8.8pt, fill: col-muted)[#l2])
    }

    block-box(0.0, 0.0, 4.1, 2.0, [Вход (кадры $0..t$)], [*21 признак* / кадр], [без утечек $R, L, r_0$], rgb("#EFF6FF"), col-ml-on)
    line((4.1, 1.0), (4.85, 1.0), mark: (end: ">"), stroke: 1.4pt + col-muted)

    block-box(4.85, 0.0, 9.25, 2.0, [Кодировщик кадра], [$21 -> 64 -> 64$], [LayerNorm + GELU], rgb("#DBEAFE"), col-ml-on)
    line((9.25, 1.0), (10.0, 1.0), mark: (end: ">"), stroke: 1.4pt + col-muted)

    block-box(10.0, 0.0, 14.9, 2.0, [Агрегация кадров], [взвешенное + макс.], [инвариантно к порядку], rgb("#ECFEFF"), col-ml-off)
    line((14.9, 1.0), (15.65, 1.0), mark: (end: ">"), stroke: 1.4pt + col-muted)

    block-box(15.65, 0.0, 19.35, 2.0, [Выходной слой], [$128 -> 64 -> 4$], [GELU + Softplus], rgb("#DBEAFE"), col-ml-on)
    line((19.35, 1.0), (20.1, 1.0), mark: (end: ">"), stroke: 1.4pt + col-muted)

    block-box(20.1, 0.0, 24.3, 2.0, [Выход: 4 числа], [$mu_(p_1), mu_(delta p_2)$], [и дисперсии $sigma_1^2, sigma_2^2$], rgb("#ECFDF5"), col-oracle)
  })
]

#v(8pt)
#grid(
  columns: (48%, 48%),
  gutter: 16pt,
  box(
    width: 100%,
    fill: col-bg-soft,
    stroke: (left: 4pt + col-ml-on, rest: 0.7pt + col-border),
    radius: 4pt,
    inset: 9pt,
    [
      #text(size: 13pt, weight: "bold", fill: col-navy)[Что подаётся на вход (21 безразмерный признак)]
      #v(3pt)
      - 6 нормированных компонент поля $hat(a), hat(b)$
      - 3 угловых инварианта пары $(hat(a), hat(b))$
      - 6 компонент нормированной дипольной невязки поля
      - Направление диполя и масштаб $log(r_"eff" \/ r_0)$
    ],
  ),
  box(
    width: 100%,
    fill: col-bg-soft,
    stroke: (left: 4pt + col-oracle, rest: 0.7pt + col-border),
    radius: 4pt,
    inset: 9pt,
    [
      #text(size: 13pt, weight: "bold", fill: col-navy)[Как обучалась нейросеть (59.2 с на CPU)]
      #v(3pt)
      - Синтетические маяки по сетке Соболя + 5 режимов траекторий
      - *Гауссова функция потерь (NLL)*: учит и среднее $mu$, и неуверенность $sigma^2$
      - 2 стадии: сначала чистые ближние, затем шумные и дальние
      - Строгие разбиения: *новые маяки* и *экстраполяция геометрии*
    ],
  ),
)
