#import "@preview/lilaq:0.2.0" as lq
#import "../theme.typ": *

#let _data-path = "../../data/s03_catboost_rl_map.json"

#let summary() = {
  let d = json(_data-path)
  d.summary
}

#let render-plot(width: 9.2cm, height: 4.9cm) = {
  let d = json(_data-path)
  let xs = d.r_mm
  let ys = d.l_mm
  let z = d.log10_ratio
  let tp = d.train_point

  // Расходящаяся палитра: зелёно-бирюзовый (ML лучше) -> белый (1x) -> красный (ML хуже)
  let div-cmap = (
    rgb("#0F766E"),
    rgb("#2DD4BF"),
    rgb("#F8FAFC"),
    rgb("#FB923C"),
    rgb("#DC2626"),
  )

  let cm = lq.colormesh(
    xs,
    ys,
    z,
    map: div-cmap,
    min: -1.0,
    max: 1.0,
    interpolation: "smooth",
  )

  let c-line = lq.contour(
    xs,
    ys,
    z,
    levels: (0.0,),
    stroke: 1.8pt + rgb("#111827"),
    label: [граница 1×],
  )

  let train-mark = lq.scatter(
    (tp.r_mm,),
    (tp.l_mm,),
    mark: "o",
    size: 7pt,
    color: rgb("#111827"),
    stroke: 1.4pt + white,
    label: [обуч. маяк],
  )

  set text(size: 10pt)
  align(center)[
    #grid(
      columns: (auto, auto),
      gutter: 6pt,
      align: (left + top, left + top),
      lq.diagram(
        width: width,
        height: height,
        xlabel: [Радиус катушки $R$, мм],
        ylabel: [Длина $L$, мм],
        legend: (position: top + right, fill: white.transparentize(12%), stroke: 0.5pt + col-border),
        cm,
        c-line,
        train-mark,
      ),
      lq.diagram(
        width: 0.42cm,
        height: height,
        xaxis: (ticks: none),
        yaxis: (
          position: right,
          mirror: (:),
          ticks: ((-1.0, [0.1×]), (0.0, [1×]), (1.0, [10×])),
        ),
        grid: none,
        ylim: (-1.0, 1.0),
        lq.rect(
          0%,
          0%,
          width: 100%,
          height: 100%,
          fill: gradient.linear(..div-cmap, angle: -90deg),
        ),
      ),
    )
  ]
}
