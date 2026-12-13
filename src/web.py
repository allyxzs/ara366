#!/usr/bin/env python3
"""Despachante web do ARA 366 (só 127.0.0.1): o PostScript não traz
sockets; página, gráfico e API são calculados pelo núcleo PostScript
(bin/ara366), aqui só validamos parâmetros e entregamos respostas."""
import os, subprocess, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# rota -> (comando, [(parâmetro, padrão, mínimo, máximo)], tipo)
ROTAS = {
    "/": ("pagina", [], "text/html; charset=utf-8"),
    "/api/grafico.svg": ("grafico", [], "image/svg+xml; charset=utf-8"),
    "/api/harmonica": ("api-harmonica",
                       [("n", 15, 3, 31)],
                       "application/json; charset=utf-8"),
    "/api/poisson": ("api-poisson",
                     [("r", 0.5, 0, 0.999), ("theta", 0, -360, 360)],
                     "application/json; charset=utf-8"),
    "/api/green": ("api-green",
                   [("x", 0, -1, 1), ("y", 0, -1, 1),
                    ("a", 0.5, -0.999, 0.999), ("b", 0, -0.999, 0.999)],
                   "application/json; charset=utf-8"),
    "/api/capacidade": ("api-capacidade",
                        [("a", 1, 0.001, 1000), ("b", 2, 0.002, 10000)],
                        "application/json; charset=utf-8"),
    "/api/saida": ("api-saida",
                   [("r", 0.5, 0, 0.999), ("alfa", 90, 0, 180)],
                   "application/json; charset=utf-8"),
    "/api/jogador": ("api-jogador",
                     [("i", 5, 0, 200), ("N", 10, 1, 200),
                      ("p", 0.6, 0.001, 0.999)],
                     "application/json; charset=utf-8"),
}


def nucleo(*args):
    r = subprocess.run([os.path.join(RAIZ, "bin", "ara366"), *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r


def valida_cruzada(rota, valores):
    """Regras que envolvem mais de um parâmetro; None se estiver ok."""
    if rota == "/api/harmonica":
        n = valores["n"]
        if n != int(n) or int(n) % 2 == 0:
            return "parâmetro n deve ser ímpar entre 3 e 31"
    if rota == "/api/green":
        if valores["x"] ** 2 + valores["y"] ** 2 > 1:
            return "z=(x,y) deve estar no disco unitário fechado"
        if valores["a"] ** 2 + valores["b"] ** 2 >= 1:
            return "w=(a,b) deve estar dentro do disco unitário"
        if ((valores["x"] - valores["a"]) ** 2
                + (valores["y"] - valores["b"]) ** 2) < 1e-8:
            return "z e w devem ser distintos"
    if rota == "/api/capacidade" and valores["b"] <= valores["a"]:
        return "é preciso 0 < a < b"
    if rota == "/api/jogador" and valores["i"] > valores["N"]:
        return "é preciso 0 <= i <= N"
    return None


class Prova(BaseHTTPRequestHandler):
    def responder(self, codigo, tipo, corpo):
        dados = corpo.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)

    def erro(self, codigo, mensagem):
        self.responder(codigo, "application/json; charset=utf-8",
                       '{"erro":"%s"}\n' % mensagem)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path not in ROTAS:
            return self.erro(404, "rota não encontrada: " + url.path)
        comando, params, tipo = ROTAS[url.path]
        qs = parse_qs(url.query)
        valores, args = {}, []
        for nome, padrao, minimo, maximo in params:
            bruto = qs.get(nome, [None])[0]
            try:
                valor = padrao if bruto is None else float(bruto)
            except ValueError:
                valor = None
            if valor is None or not (minimo <= valor <= maximo):
                return self.erro(
                    400, "parâmetro %s fora do intervalo [%s, %s]"
                    % (nome, minimo, maximo))
            valores[nome] = valor
            args.append(repr(valor))
        problema = valida_cruzada(url.path, valores)
        if problema:
            return self.erro(400, problema)
        resultado = nucleo(comando, *args)
        if resultado.returncode != 0:
            return self.erro(400, resultado.stdout.strip().split("\n")[0]
                             or "parâmetros inválidos")
        self.responder(200, tipo, resultado.stdout)

    def nao_get(self):
        self.erro(405, "método não permitido")

    do_POST = do_PUT = do_DELETE = do_PATCH = nao_get

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 3660
    print("ARA 366 ouvindo em http://127.0.0.1:%d/ (Ctrl+C para parar)" % porta)
    HTTPServer(("127.0.0.1", porta), Prova).serve_forever()
