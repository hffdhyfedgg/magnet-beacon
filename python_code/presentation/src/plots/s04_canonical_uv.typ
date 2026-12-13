#import "_common.typ": *
#let render-plot(width: 100%, height: 6.8cm) = {
  let d = json("../../data/s04_canonical_uv.json")
  let pts = d.points
  plot-from-json(
    "../../data/s04_canonical_uv.json",
    width: width,
    height: height,
    legend-pos: top + left,
    extra: (
      lq.plot(
        (pts.A.u, pts.B.u),
        (pts.A.v, pts.B.v),
        stroke: none,
        mark: "o",
        mark-size: 7pt,
        color: col-navy,
        label: "Маяки A и B",
      ),
      lq.plot(
        (pts.uv_avg.u,),
        (pts.uv_avg.v,),
        stroke: none,
        mark: "s",
        mark-size: 8pt,
        color: col-oracle,
        label: "Среднее в (u, v): p₁ = 1.50",
      ),
      lq.plot(
        (pts.naive_rl_avg.u,),
        (pts.naive_rl_avg.v,),
        stroke: none,
        mark: "^",
        mark-size: 9pt,
        color: col-dipole,
        label: "Среднее в (R, L): уход с линии (p₁ = 1.93)",
      ),
    ),
  )
}
