#import "../theme.typ": *

== Задача: навигация по магнитному полю маяка

#grid(
  columns: (48%, 50%),
  gutter: 16pt,
  visual-frame(
    cetz.canvas(length: 1.05cm, {
      import cetz.draw: *
      // Катушка X (горизонтальная)
      rect((-2.2, -0.5), (2.2, 0.5), stroke: 1.8pt + col-ml-on, fill: col-ml-on.transparentize(88%), radius: 0.15)
      line((-2.7, 0), (2.9, 0), mark: (end: ">"), stroke: 1.2pt + col-ml-on)
      content((2.8, 0.48), text(size: 12pt, fill: col-ml-on, weight: "bold")[$B_x$])

      // Катушка Y (вертикальная)
      rect((-0.5, -2.2), (0.5, 2.2), stroke: 1.8pt + col-oracle, fill: col-oracle.transparentize(88%), radius: 0.15)
      line((0, -2.7), (0, 2.7), mark: (end: ">"), stroke: 1.2pt + col-oracle)
      content((0.48, 2.55), text(size: 12pt, fill: col-oracle, weight: "bold")[$B_y$])

      // Размеры L и R (разнесены без наездов)
      line((-2.2, -0.9), (2.2, -0.9), mark: (start: ">", end: ">"), stroke: 0.9pt + col-muted)
      content((1.45, -1.25), text(size: 11pt, fill: col-muted)[длина $L$])

      line((2.5, -0.5), (2.5, 0.5), mark: (start: ">", end: ">"), stroke: 0.9pt + col-muted)
      content((3.45, -0.35), text(size: 11pt, fill: col-muted)[радиус $R$])

      // Датчик в точке r
      circle((3.35, 2.15), radius: 0.14, fill: col-dipole, stroke: none)
      line((0, 0), (3.22, 2.08), stroke: (paint: col-true, dash: "dashed", thickness: 1.1pt), mark: (end: ">"))
      content((3.35, 2.55), text(size: 12pt, weight: "bold", fill: col-dipole)[Датчик $r$])
    }),
    note: [Маяк: две ортогональные катушки с переменным током],
  ),
  [
    #v(8pt)
    - Датчик измеряет два ортогональных поля $arrow(B)$ и вычисляет координату $r$
    #v(6pt)
    - Вдали маяк эквивалентен точечному диполю — задача решается аналитически
    #v(6pt)
    - Вблизи от маяка форма катушек (длинна $L$ и радиус $R$) сильно искажает магнитное поле
    // #v(6pt)
    // - Два независимых канала ($B_x, B_y$) делают геометрию катушек полностью наблюдаемой
  ],
)
