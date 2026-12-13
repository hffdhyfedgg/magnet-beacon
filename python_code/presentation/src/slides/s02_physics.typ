#import "../theme.typ": *
#import "../plots/s02_dipole_near_zone.typ" as p_s02

== Проблема: ошибка диполя в ближней зоне

#grid(
  columns: (52%, 46%),
  gutter: 14pt,
  visual-frame(
    image("../../images/s01_traj_3d.svg", height: 8.8cm),
    note: [Траектория датчика: истина, дипольная оценка и ML-калибратор],
  ),
  [
    #visual-frame(
      p_s02.render-plot(width: 100%, height: 4.8cm),
      note: [Рост ошибки дипольной модели при приближении к маяку],
    )
    #v(4pt)
    #kpi-box(
      "526 мм",
      "95-й перцентиль ошибки на дистанции [1.05, 1.5); в 64.8% ближних точек решатель не сходится",
      title: "Навигация чисто по дипольной модели",
      accent: col-dipole,
    )
  ],
)
