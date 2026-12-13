// Общий модуль графиков на базе @preview/lilaq
#import "@preview/lilaq:0.2.0" as lq
#import "../theme.typ": *

#let series-stroke(key) = {
  let col = series-color(key)
  if key == "ml_offline" or key == "oracle" or key == "ml_online_far" {
    (paint: col, thickness: 1.8pt, dash: "dashed")
  } else if key == "ekf" {
    (paint: col, thickness: 1.8pt, dash: "dash-dotted")
  } else {
    (paint: col, thickness: 2.0pt)
  }
}

#let responsive-diagram(
  width: 100%,
  height: 9.0cm,
  ..args,
) = {
  box(width: width)[
    #layout(size => {
      let plot-w = if type(width) == length {
        calc.max(3.5cm, width * 0.78)
      } else {
        calc.max(3.5cm, size.width * 0.78)
      }
      set text(size: 10pt)
      lq.diagram(
        width: plot-w,
        height: height,
        ..args,
      )
    })
  ]
}

#let plot-from-json(
  json-path,
  width: 100%,
  height: 9.5cm,
  xlabel-override: none,
  ylabel-override: none,
  legend-pos: top + right,
  show-p95: false,
  extra: (),
) = {
  let d = json(json-path)
  let xs = d.x
  let xl = if xlabel-override != none { xlabel-override } else { d.xlabel }
  let yl = if ylabel-override != none { ylabel-override } else { d.ylabel }
  let xsc = if "xscale" in d { d.xscale } else { "linear" }
  let ysc = if "yscale" in d { d.yscale } else { "linear" }
  let ptype = d.at("plot_type", default: "line")
  let cats = d.at("categories", default: none)

  let curves = ()
  for s in d.series {
    let sx = s.at("x", default: xs)
    let yhi = s.at("y_hi", default: none)
    if ptype == "scatter" {
      curves.push(lq.plot(
        sx,
        s.y,
        stroke: none,
        mark: "o",
        color: series-color(s.key),
        label: s.label,
      ))
    } else if cats != none {
      curves.push(lq.plot(
        sx,
        s.y,
        mark: "o",
        stroke: series-stroke(s.key),
        label: s.label,
      ))
    } else {
      let main-lbl = if show-p95 and yhi != none { s.label + " (медиана p50)" } else { s.label }
      curves.push(lq.plot(
        sx,
        s.y,
        mark: none,
        stroke: series-stroke(s.key),
        label: main-lbl,
      ))
      if show-p95 and yhi != none {
        curves.push(lq.plot(
          sx,
          yhi,
          mark: none,
          stroke: (paint: series-color(s.key), thickness: 1.5pt, dash: "dashed"),
          label: s.label + " (95-й перцентиль)",
        ))
      }
    }
  }

  let xaxis-cfg = if cats != none {
    (ticks: cats.enumerate().map(((i, c)) => (i, text(size: 8.5pt)[#c])))
  } else {
    (:)
  }

  box(width: width)[
    #responsive-diagram(
      width: 100%,
      height: height,
      xlabel: [#xl],
      ylabel: [#yl],
      xscale: xsc,
      yscale: ysc,
      xaxis: xaxis-cfg,
      legend: (position: legend-pos),
      ..curves,
      ..extra,
    )
    #if d.at("is_placeholder", default: false) [
      #v(-0.4em)
      #align(right)[#tbd("заполнить данными " + d.at("source", default: ""))]
    ]
  ]
}
