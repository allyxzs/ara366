# Changelog

## 1.0.0 — 2026-12-13

- Lançamento inicial do ARA 366: teoria do potencial em PostScript
  (Ghostscript), slogan "O equilíbrio desenha", porta web 3660.
- Núcleo em `src/potencial.ps`: laplaciano discreto, harmônica por
  relaxação SOR, princípio do máximo, valor médio, núcleo de Poisson
  do disco, função de Green, capacidade, saída browniana e ruína do
  jogador; 88 testes internos com âncoras conferidas em Python.
- Identidade de prova de prelo de gráfica offset: marcas de corte e
  de registro CMYK, papel jornal; `grafico.svg` e página HTML gerados
  pelo próprio núcleo PostScript.
- Despachante web mínimo em Python (`src/web.py`), só em 127.0.0.1,
  porque o PostScript não tem sockets; API JSON com 200/400/404/405.
