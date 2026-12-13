#import "_common.typ": *
// Точные данные из reports/gate0/gate0_report.md (l=5, 2 итерации против диполя)
#let render-plot(width: 100%, height: 8.8cm) = {
  let zones = (1, 2, 3, 4, 5)
  let dip-p95 = (345.4, 292.5, 268.8, 236.6, 164.2)
  let l5-p95  = (268.4, 259.1, 185.0,  88.0,   7.4)
  responsive-diagram(
    width: width,
    height: height,
    xlabel: [Зона дальности ρ (1..5)],
    ylabel: [Ошибка p95 позиции (мм)],
    legend: (position: top + right),
    lq.plot(zones, dip-p95, mark: "o", stroke: series-stroke("dipole"), label: "Диполь"),
    lq.plot(zones, l5-p95, mark: "s", stroke: series-stroke("ekf"), label: "Мультиполь l=5 (2 ит.)"),
  )
}
