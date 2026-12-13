#import "../theme.typ": *
#import "../plots/s06_uncertainty_by_mode.typ" as p_s06

== Защита от сбоев: откат к диполю

#grid(
  columns: (46%, 52%),
  gutter: 14pt,
  visual-frame(
    diagram-dot("../../diagrams/safety.dot", width: 78%),
    note: [Алгоритм допуска: проверка дальности, конуса и невязки поля],
  ),
  visual-frame(
    p_s06.render-plot(width: 100%, height: 7.2cm),
    note: [Веса доверия к оценке геометрии и общая уверенность по типам траекторий],
  ),
)
