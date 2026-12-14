#!/usr/bin/env python3
"""
Panel de administracion del laboratorio DKS (deliberadamente inseguro).
Credenciales por defecto admin / Panel-DKS-2026 (las mismas que guarda Redis).
Solo biblioteca estandar: no necesita instalar nada.
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

USUARIO = "admin"
PASSWORD = "Panel-DKS-2026"   # credencial por defecto, tambien guardada en Redis

LOGIN = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Panel DKS</title></head><body style="font-family:sans-serif;max-width:480px;margin:60px auto">
<h2>Panel de administracion - DKS</h2>
{msg}
<form method="POST" action="/">
  <p>Usuario: <input name="usuario" autofocus></p>
  <p>Contrasena: <input name="password" type="password"></p>
  <p><button type="submit">Entrar</button></p>
</form>
<p style="color:#888;font-size:.8em">Servidor de pruebas. Credenciales por defecto sin cambiar.</p>
</body></html>"""

OK = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Panel DKS</title></head><body style="font-family:sans-serif;max-width:560px;margin:60px auto">
<h2>Bienvenido, admin</h2>
<p>Has entrado reutilizando una credencial encontrada en otro servicio (Redis).</p>
<p><b>FLAG{reutilizacion_credenciales_dks}</b></p>
<hr>
<p>Ultima etapa: el secreto final esta en la base de datos <b>MySQL</b> (3306/tcp).
Reutiliza las credenciales de la cuenta <b>soporte</b>.</p>
</body></html>"""


class Panel(BaseHTTPRequestHandler):
    def _send(self, html, code=200):
        body = html.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self._send(LOGIN.format(msg=""))

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        data = parse_qs(self.rfile.read(n).decode("utf-8", "replace"))
        u = data.get("usuario", [""])[0]
        p = data.get("password", [""])[0]
        if u == USUARIO and p == PASSWORD:
            self._send(OK)
        else:
            self._send(LOGIN.format(
                msg='<p style="color:#c00">Credenciales incorrectas.</p>'), 401)

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 80), Panel).serve_forever()
