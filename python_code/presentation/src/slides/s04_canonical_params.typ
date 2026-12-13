#import "../theme.typ": *

== Ключевая идея: канонические координаты (u, v)

#grid(
  columns: (48%, 48%),
  gutter: 16pt,
  // Левая панель: нелинейное пространство (R, L)
  box(
    width: 100%,
    fill: col-bg-soft,
    stroke: 0.8pt + col-border,
    radius: 5pt,
    inset: 8pt,
    [
      #align(center)[#text(size: 13pt, weight: "bold", fill: col-dipole)[Пространство $(R, L)$: кривая одинакового октуполя]]
      #v(2pt)
      #align(center)[
        #cetz.canvas(length: 1cm, {
          import cetz.draw: *
          // Оси
          line((0, 0), (8.2, 0), mark: (end: ">"), stroke: 1.1pt + col-muted)
          line((0, 0), (0, 5.2), mark: (end: ">"), stroke: 1.1pt + col-muted)
          content((7.8, -0.35), text(size: 10pt)[$R$])
          content((-0.35, 5.0), text(size: 10pt)[$L$])

          // Гипербола L = sqrt(p1 + 3 R^2) — выпуклая кривая
          let pts = range(0, 36).map(i => {
            let x = i * 0.21
            let y = calc.sqrt(1.6 + 0.42 * x * x)
            (x, y)
          })
          line(..pts, stroke: (paint: col-oracle, thickness: 2pt, dash: "dashed"))
          content((5.8, 4.75), text(size: 9.5pt, fill: col-oracle, weight: "bold")[одинаковое искажение поля])

          // Точки A и B на кривой
          let ax = 0.6
          let ay = calc.sqrt(1.6 + 0.42 * ax * ax)
          let bx = 7.0
          let by = calc.sqrt(1.6 + 0.42 * bx * bx)

          // Хорда между A и B (явно ВЫШЕ кривой!)
          line((ax, ay), (bx, by), stroke: (paint: col-dipole, thickness: 1.5pt, dash: "dotted"))
          circle((ax, ay), radius: 0.12, fill: col-navy, stroke: none)
          content((ax + 0.35, ay - 0.3), text(size: 10pt, weight: "bold", fill: col-navy)[$A$])
          circle((bx, by), radius: 0.12, fill: col-navy, stroke: none)
          content((bx + 0.3, by - 0.3), text(size: 10pt, weight: "bold", fill: col-navy)[$B$])

          // Середина хорды (среднее в R, L) и точка на кривой под ней
          let mx = (ax + bx) / 2
          let my = (ay + by) / 2
          let cy = calc.sqrt(1.6 + 0.42 * mx * mx)

          // Вертикальная стрелка ошибки Δp1
          line((mx, cy), (mx, my), mark: (start: ">", end: ">"), stroke: 1.5pt + col-dipole)
          // Треугольник-маркер (крупный и заметный)
          line((mx, my + 0.22), (mx - 0.19, my - 0.12), (mx + 0.19, my - 0.12), close: true, fill: col-dipole, stroke: none)
          content((mx - 1.55, my + 0.55), text(size: 9.5pt, weight: "bold", fill: col-dipole)[Среднее в $(R, L)$])
          content((mx + 1.45, (my + cy) / 2 - 0.1), text(size: 9.5pt, weight: "bold", fill: col-dipole)[уход с кривой ($Delta p_1 != 0$)])
        })
      ]
    ],
  ),
  // Правая панель: линейное пространство (u, v)
  box(
    width: 100%,
    fill: col-bg-soft,
    stroke: 0.8pt + col-border,
    radius: 5pt,
    inset: 8pt,
    [
      #align(center)[#text(size: 13pt, weight: "bold", fill: col-oracle)[Пространство $(u, v) = (R^2, L^2)\/r_0^2$: прямая линия]]
      #v(2pt)
      #align(center)[
        #cetz.canvas(length: 1cm, {
          import cetz.draw: *
          // Заливка физического конуса u >= 0, v >= 0
          rect((0, 0), (8.0, 5.0), fill: col-oracle.transparentize(93%), stroke: none)
          content((6.1, 0.55), text(size: 9.5pt, fill: col-oracle, weight: "bold")[Физический конус $u >= 0, v >= 0$])

          // Оси
          line((0, 0), (8.2, 0), mark: (end: ">"), stroke: 1.1pt + col-muted)
          line((0, 0), (0, 5.2), mark: (end: ">"), stroke: 1.1pt + col-muted)
          content((7.8, -0.35), text(size: 10pt)[$u = (R\/r_0)^2$])
          content((-0.45, 5.0), text(size: 10pt)[$v$])

          // Прямая v = p1 + 3u
          let p0 = (0.0, 1.3)
          let p1 = (7.4, 4.7)
          line(p0, p1, stroke: (paint: col-oracle, thickness: 2pt, dash: "dashed"))
          content((2.6, 4.4), text(size: 9.5pt, fill: col-oracle, weight: "bold")[прямая $v - 3u = p_1$])

          // Точки A и B на прямой
          let ax = 0.8
          let ay = 1.3 + (4.7 - 1.3) * (ax / 7.4)
          let bx = 6.8
          let by = 1.3 + (4.7 - 1.3) * (bx / 7.4)
          circle((ax, ay), radius: 0.12, fill: col-navy, stroke: none)
          content((ax + 0.3, ay - 0.35), text(size: 10pt, weight: "bold", fill: col-navy)[$A$])
          circle((bx, by), radius: 0.12, fill: col-navy, stroke: none)
          content((bx + 0.3, by - 0.35), text(size: 10pt, weight: "bold", fill: col-navy)[$B$])

          // Середина точно на прямой!
          let mx = (ax + bx) / 2
          let my = (ay + by) / 2
          rect((mx - 0.15, my - 0.15), (mx + 0.15, my + 0.15), fill: col-oracle, stroke: none)
          content((mx + 0.3, my + 0.65), text(size: 9.5pt, weight: "bold", fill: col-oracle)[Среднее в $(u, v)$ строго на прямой ($Delta p_1 = 0$)])
        })
      ]
    ],
  ),
)

#v(6pt)
#grid(
  columns: (38%, 60%),
  gutter: 14pt,
  box(
    width: 100%,
    fill: col-bg-soft,
    stroke: (left: 4pt + col-navy, rest: 0.7pt + col-border),
    radius: 4pt,
    inset: 8pt,
    [
      $ u = (R / r_0)^2 >= 0, quad v = (L / r_0)^2 >= 0 $
      $ p_1 = v - 3 u quad ("ведущий октуполь") $
    ],
  ),
  [
    - *Одинаковое поле* соответствует кривой в $(R, L)$, но *прямой* в $(u, v)$
    - Усреднение оценок по кадрам в $(u, v)$ не искажает октупольный момент
    - Условие $u >= 0, v >= 0$ исключает физически невозможные катушки
  ],
)
