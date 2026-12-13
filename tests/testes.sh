#!/bin/sh
# Verificações de integração do ARA 366 (o núcleo numérico é
# testado dentro do PostScript, via `./bin/ara366 test`).
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$DIR"
falhas=0
total=0
confere() {
  total=$((total + 1))
  if [ "$2" != "$3" ]; then
    echo "FALHOU: $1 (obtido=$2 esperado=$3)"
    falhas=$((falhas + 1))
  fi
}
confere "versão" "$(./bin/ara366 --version)" "ARA 366 1.0.0"
confere "api-poisson núcleo" \
  "$(./bin/ara366 api-poisson 0.5 0 | grep -o '"nucleo":[0-9.]*')" \
  '"nucleo":3.000000'
confere "api-jogador sucesso" \
  "$(./bin/ara366 api-jogador 5 10 0.6 | grep -o '"sucesso":[0-9.]*')" \
  '"sucesso":0.883636'
confere "api-saida arco" \
  "$(./bin/ara366 api-saida 0.5 90 | grep -o '"probabilidade_arco":[0-9.]*')" \
  '"probabilidade_arco":0.795167'
confere "api-capacidade anel" \
  "$(./bin/ara366 api-capacidade 1 2 | grep -o '"capacidade_anel":[0-9.]*')" \
  '"capacidade_anel":9.064720'
confere "api-harmonica centro" \
  "$(./bin/ara366 api-harmonica 15 | grep -o '"centro":[0-9.]*')" \
  '"centro":0.250000'
confere "grafico é o gerador PostScript" \
  "$(./bin/ara366 grafico | md5sum | cut -d' ' -f1)" \
  "$(md5sum assets/grafico.svg | cut -d' ' -f1)"
confere "grafico tem registro CMYK" \
  "$(grep -c 'REGISTRO CMYK' assets/grafico.svg)" "1"
confere "página tem formulários" \
  "$(./bin/ara366 pagina | grep -c '<form')" "6"
confere "página menciona ARA 366" \
  "$(./bin/ara366 pagina | grep -c 'ARA 366')" "3"
echo "$((total - falhas))/$total testes de integração passaram"
[ "$falhas" -eq 0 ]
