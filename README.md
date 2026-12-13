<p align="center"><img src="assets/logo.svg" alt="ARA 366 — prova de prelo com equipotenciais e tira CMYK" width="820"></p>

# ARA 366 — Teoria do potencial em PostScript

**O equilíbrio desenha.**

<p align="center"><img src="assets/demo.gif" alt="Demonstração do ARA 366 no terminal" width="820"></p>

Uma função harmônica é uma membrana em equilíbrio: em cada ponto ela
vale a média dos vizinhos. Desta única regra — o laplaciano nulo —
saem o princípio do máximo, a propriedade do valor médio, o núcleo de
Poisson do disco, a função de Green, a capacidade e até a
probabilidade de um movimento browniano sair por um arco da
fronteira. O ARA 366 calcula tudo isso em **PostScript**, a linguagem
que nasceu para descrever a página impressa, executada pelo
Ghostscript. A identidade visual é a de uma **prova de prelo de
gráfica offset**: papel jornal, marcas de corte, marcas de registro e
tira de cores CMYK.

<p align="center"><img src="assets/print.png" alt="Saída da demonstração do ARA 366" width="820"></p>

<p align="center"><img src="assets/grafico.svg" alt="Grade harmônica 15x15 e núcleo de Poisson, gerados pelo núcleo PostScript" width="820"></p>

O gráfico acima não é um desenho à mão: é gerado pelo próprio núcleo
PostScript (`./bin/ara366 grafico`), que resolve a grade harmônica
15×15 por relaxação SOR e traça o núcleo de Poisson P(0,5, θ) ponto a
ponto, dentro da folha com marcas de corte e registro.

## Resultados reais

Valores produzidos pela demonstração (`./bin/ara366 demo`, 52 linhas
determinísticas) e conferidos antes, de forma independente, em
Python:

| Grandeza | Valor |
| --- | --- |
| Centro da harmônica 15×15 (topo = 1, lados = 0) | 0,250000 |
| Valor em (0,5; 0,75) na grade 15×15 | 0,539325 |
| Máximo / mínimo no interior (princípio do máximo) | 0,874078 / 0,004295 |
| Iterações SOR até convergir (grade 15×15) | 47 |
| u = eˣ·cos y em (0,5; 0,5) | 1,446889 |
| Média de x²−y² no círculo r = 0,5 em torno de (0,2; 0,1) | 0,030000 (= valor no centro) |
| Núcleo de Poisson P(0,5; 0°) / P(0,5; 90°) / P(0,5; 180°) | 3,000000 / 0,600000 / 0,333333 |
| Extensão harmônica de cos θ em r = 0,5, θ = 0 | 0,500000 |
| Green do disco G(0; w = 0,5) = ln 2 | 0,693147 |
| G na fronteira (z = 1; w = 0,5) | 0,000000 |
| Solução fundamental Φ(0,5) = −ln(0,5)/(2π) | 0,110318 |
| Capacidade do anel 1 < r < 2 | 9,064720 |
| P(sair pelo arco de ±90° partindo de r = 0,5) | 0,795167 |
| P(sair pelo arco de ±60° partindo de r = 0,5) | 0,666667 |
| Jogador i = 5, N = 10, p = 0,6: sucesso / duração | 0,883636 / 19,181814 |
| Equação de Poisson −Δu = 1: centro nas grades 7 / 15 / 31 | 0,072782 / 0,073445 / 0,073614 |

O centro da harmônica é exatamente 1/4 por simetria (somando as
quatro rotações do problema, cada lado vira o topo uma vez) — um bom
teste de sanidade do solver. O centro da equação de Poisson cresce
ao refinar a grade, aproximando-se do valor contínuo.

## Como rodar

Pré-requisito: Ghostscript (`gs`). No Ubuntu/Debian:

```sh
sudo apt-get install -y ghostscript
```

O lançador `bin/ara366` procura o `gs` em `$GS`, em
`~/ghostscript-ara366` (extração local dos pacotes, sem instalação
global) ou no `PATH`. Não há dependências de rede nem pacotes
externos; o Python 3 só entra no despachante web e na geração das
imagens de demonstração.

```sh
./bin/ara366 --version     # ARA 366 1.0.0
./bin/ara366 demo          # demonstração determinística
./bin/ara366 test          # 88 testes internos do núcleo
make test                  # testes internos + de integração
make grafico               # regenera assets/grafico.svg
./bin/ara366 serve         # http://127.0.0.1:3660/
```

## Comandos

```console
$ ./bin/ara366 harmonica 7
harmônica discreta, grade 7x7 (topo=1, lados=0)
centro                         = 0.250000
valor em (0.5, 0.75)           = 0.536079
máximo interior                = 0.749292
mínimo interior                = 0.017413
resíduo máximo                 = 0.000000
iterações SOR                  = 24

$ ./bin/ara366 poisson 0.5 90
núcleo de Poisson P(r, theta)   = 0.600000
densidade de saída P/(2 pi)    = 0.095493
média de P no círculo          = 1.000000
extensão de cos(theta)         = 0.000000

$ ./bin/ara366 jogador 5 10 0.6
probabilidade de sucesso       = 0.883636
probabilidade de ruína         = 0.116364
duração esperada               = 19.181814

$ ./bin/ara366 saida 0.5 90
P(sair pelo arco [-alfa, alfa]) = 0.795167
P(sair pelo arco complementar)  = 0.204833

$ ./bin/ara366 capacidade 1 2
capacidade do anel a < r < b   = 9.064720
capacidade log do disco R=b    = 2.000000
potencial em r=raiz(a b)       = 0.500000

$ ./bin/ara366 green 0 0 0.5 0
G(z, w) do disco               = 0.693147
distância |z - w|              = 0.500000
fundamental Phi(|z-w|)         = 0.110318
```

| Comando | O que faz |
| --- | --- |
| `demo` | Demonstração determinística completa |
| `harmonica [n]` | Grade harmônica n×n (n ímpar, 3–31), topo = 1, lados = 0, por SOR |
| `laplaciano [x y]` | x²−y², eˣ·cos y e ln r com laplaciano discreto de 5 pontos (h = 0,05) |
| `poisson [r theta]` | Núcleo de Poisson do disco, densidade, média e extensão de cos θ |
| `green [x y a b]` | Função de Green do disco G(z, w) e solução fundamental |
| `capacidade [a b]` | Capacidade do condensador anular e capacidade logarítmica |
| `saida [r alfa]` | Medida harmônica do arco [−alfa, alfa] (saída browniana) |
| `jogador [i N p]` | Ruína do jogador: sucesso, ruína e duração esperada |
| `grafico` | Emite o `grafico.svg` (prova de prelo) em stdout |
| `pagina` | Emite a página HTML da prova em stdout |
| `serve [--port 3660]` | Servidor web local, só em 127.0.0.1 |
| `test` | Testes internos do núcleo PostScript |
| `--version` | Versão |

## Interface web e API

`./bin/ara366 serve` sobe a prova de prelo em
`http://127.0.0.1:3660/` — somente na interface local. A página, o
gráfico e todas as respostas JSON são calculados pelo núcleo
PostScript; como o PostScript não tem sockets, `src/web.py` é apenas
um despachante mínimo que valida parâmetros e entrega o resultado
(200 em sucesso, 400 para parâmetro fora do intervalo ou combinação
inválida, 404 para rota desconhecida e 405 para método não-GET).

| Rota | Parâmetros | Resposta |
| --- | --- | --- |
| `GET /` | — | Página HTML da prova, com calculadoras |
| `GET /api/grafico.svg` | — | Gráfico SVG gerado pelo núcleo |
| `GET /api/harmonica` | `n` ímpar, 3–31 | centro, valor em (0,5; 0,75), máximo/mínimo, resíduo, iterações |
| `GET /api/poisson` | `r` em [0; 0,999], `theta` em graus | núcleo, densidade, média, extensão de cos θ |
| `GET /api/green` | `x y a b` | Green do disco, distância, fundamental |
| `GET /api/capacidade` | `a b` com 0 < a < b | capacidade do anel e logarítmica |
| `GET /api/saida` | `r` em [0; 0,999], `alfa` em [0; 180] | probabilidade do arco e do complemento |
| `GET /api/jogador` | `i N p` | sucesso, ruína, duração esperada |

```console
$ curl 'http://127.0.0.1:3660/api/jogador?i=5&N=10&p=0.6'
{"i":5.000000,"N":10.000000,"p":0.600000,"sucesso":0.883636,"ruina":0.116364,"duracao_esperada":19.181814}
```

## Testes

```sh
make test
```

- **88 testes internos** em PostScript (`./bin/ara366 test`):
  harmônicas clássicas e laplaciano discreto, valor médio em
  círculos, núcleo de Poisson e sua média, extensão de cos θ, Green
  (simetria, fronteira nula, positividade), solução fundamental,
  dipolo, capacidade, saída browniana, jogador (justo e viciado,
  simetria p ↔ 1−p, durações), grades harmônicas 7×7 e 15×15
  (centro, princípio do máximo, resíduo, simetria, valor médio
  discreto), equação de Poisson em três grades e autovalor discreto
  do laplaciano. As âncoras numéricas foram conferidas antes, de
  forma independente, em Python.
- **10 testes de integração** em shell (`tests/testes.sh`): versão,
  respostas da API, `grafico.svg` byte a byte igual ao gerador e
  página com os seis formulários.
- O CI (`.github/workflows/ci.yml`, Ubuntu 24.04) instala o
  Ghostscript, roda `make test`, a demo e confere que
  `make grafico` não altera `assets/grafico.svg`.

## Estrutura

```
ara366/
├── bin/ara366            lançador (acha o gs; traduz argumentos)
├── src/
│   ├── potencial.ps      núcleo matemático em PostScript
│   └── web.py            despachante HTTP mínimo (só 127.0.0.1)
├── tests/testes.sh       integração (versão, API, gráfico, página)
├── tools/make_gifs.py    gera demo.gif e print.png da saída real
├── assets/               logo.svg, grafico.svg, demo.gif, print.png
├── Makefile              build / test / demo / grafico / serve / clean
└── .github/workflows/    CI com Ghostscript no Ubuntu 24.04
```

## Ressalvas honestas

- Os reais do PostScript têm **precisão simples** (cerca de 7 dígitos
  decimais). É por isso que o laplaciano discreto usa h = 0,05 (com
  h menor, o cancelamento destrói o resultado), que o SOR para com
  variação máxima abaixo de 5×10⁻⁷ e que alguns sextos dígitos
  diferem do cálculo em precisão dupla — por exemplo, a duração do
  jogador sai 19,181814 em vez de 19,181818. As tolerâncias dos
  testes refletem isso.
- O PostScript não recebe `argv` nem tem sockets: o lançador passa os
  argumentos como `-sComando=`/`-sArgN=` do Ghostscript e o servidor
  web é um despachante Python documentado. Nenhuma conta é delegada
  ao Python — página, gráfico e JSON nascem no núcleo `.ps`.
- A função de Green usa a convenção G(z, w) = ln(|1−w̄z|/|z−w|), sem
  o fator 1/(2π); a solução fundamental Φ carrega esse fator.
- A grade harmônica é o problema discreto de 5 pontos no quadrado
  unitário, não a solução contínua em série de Fourier; os valores
  convergem para os contínuos ao refinar, como mostra a equação de
  Poisson nas grades 7, 15 e 31.
- Ângulos são em graus na interface (o PostScript trabalha em graus
  nativamente em `sin`/`cos`/`atan`).

## Licença

MIT — veja [LICENSE](LICENSE). Projeto de **allyxzs**, família ARA de
agentes matemáticos.
