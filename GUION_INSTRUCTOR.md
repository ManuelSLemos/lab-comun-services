# Guion del instructor — Ataques a servicios comunes (2 h)

Guion de **tiempos y notas** para impartir. El contenido desarrollado (qué
decir y qué comandos) está en `GUION_CLASE_COMPLETO.md`; aquí va el reparto y
los avisos prácticos.

## Antes de empezar (haz esto con antelación)

- [ ] `cd docker && docker compose up -d` y `docker compose ps` → 7 en *running*.
- [ ] Espera ~30 s a que MySQL termine de inicializar (`docker logs dks-mysql | grep "ready for connections"`).
- [ ] Prueba la cadena entera una vez (tienes `soluciones/soluciones.md`).
- [ ] Si vas a usar el contenedor atacante en vivo: `docker compose --profile atacante up -d --build` (¡la 1ª vez descarga Kali, hazlo con tiempo!). Si no, atacas desde el host/tu Kali.
- [ ] Ten abiertas 2-3 terminales.

## Reparto de tiempo (120 min)

| Bloque | Min | Tema |
|--------|-----|------|
| 0 | 0–5    | Presentación de la sesión y objetivos |
| **A — Teoría** | | |
| A0 | 5–15   | **Repaso** de lo ya visto (contraseñas/hydra, Metasploit, searchsploit, análisis de vulns) y cómo encaja hoy |
| A1 | 15–25  | Enumeración orientada al servicio (nmap + NSE por servicio) |
| A2 | 25–50  | Peculiaridades por servicio: SMB (sesión nula), SNMP (community strings), servicios sin auth, FTP anónimo, HTTP cred. por defecto |
| A3 | 50–60  | Reutilización de credenciales y movimiento lateral |
| **B — Práctica** | | |
| B0 | 60–65  | Arranque del laboratorio y enumeración (todos a la vez) |
| B1 | 65–105 | Recorrido guiado servicio a servicio (las 7 banderas) |
| B2 | 105–115| Reserva: Metasploit auxiliary / searchsploit / spraying |
| 9  | 115–120| Cierre: la credencial reutilizada como hallazgo clave + remediaciones |

> **Si vas corto de tiempo:** haz tú en vivo FTP→SNMP→SMB→SSH (hasta conseguir
> shell) y deja Redis→Web→MySQL como práctica autónoma con el enunciado.
> **Si sobra tiempo:** entra al bloque B2 (reserva), que da mucho juego.

## Notas por servicio (lo que suele fallar en clase)

- **nmap SNMP:** es UDP, hay que usar `-sU` y suele pedir `sudo`/`root`. Recuerda
  que el escaneo UDP es lento; limita a `-p 161`.
- **SMB:** si `enum4linux` no está, con `smbclient -N -L //objetivo` basta para
  ver los shares. Samba moderno deshabilita SMB1; no pasa nada, la sesión nula
  sobre SMB2/3 lista igual el share invitado.
- **hydra:** `-f` para que pare al primer acierto; `-t 4` para no saturar. El
  diccionario del lab ya contiene la buena (posición intencionada, ni la 1ª ni
  la última).
- **SSH:** el usuario es `soporte`, shell real; el *home* tiene `pista.txt`.
- **Redis:** `redis-cli -h objetivo` sin `-a`; `KEYS *` lo enseña todo.
- **MySQL:** la gracia es que `soporte` usa **la misma** contraseña del SMB/SSH.
  Que lo descubran ellos, no lo adelantes.

## Mensaje que debe quedar

> Ningún servicio estaba "hackeado" de forma espectacular: cada uno tenía un
> **fallo de configuración corriente** (anónimo, comunidad por defecto, sesión
> nula, sin auth, credencial por defecto). Lo que convierte eso en un compromiso
> total es la **reutilización de una credencial**. La defensa no es solo parchear
> versiones: es configurar bien cada servicio y **no repetir contraseñas**.

## Apagar al terminar
```bash
cd docker && docker compose --profile atacante down
```
