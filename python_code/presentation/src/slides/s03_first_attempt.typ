#import "../theme.typ": *
#import "../plots/s03_legacy_distance_bins.typ" as p_bins
#import "../plots/s03_legacy_error_dist.typ" as p_dist

== Первая попытка: поправка координат

#grid(
  columns: (48%, 48%),
  gutter: 14pt,
  visual-frame(
    p_bins.render-plot(width: 100%, height: 5.8cm),
    note: [Ошибка по дистанциям: без шума поправка ухудшает ответ],
  ),
  visual-frame(
    p_dist.render-plot(width: 100%, height: 5.8cm),
    note: [Распределение ошибок: выигрыш только за счёт сглаживания шума],
  ),
)

#v(6pt)
#grid(
  columns: (34%, 64%),
  gutter: 14pt,
  kpi-box([#tbd("прогон CatBoost")], "ухудшение точности на бесшумных данных", title: "Покадровая поправка", accent: col-dipole),
  [
    - Сеть обучалась предсказывать смещение координат напрямую для каждого кадра
    - Признаки содержали абсолютные величины поля, выдающие размер катушек
    - На новом маяке модель теряла точность и переобучалась на траекторный шум
  ],
)
