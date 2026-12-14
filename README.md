# Laboratorio DKS — Ataques a servicios comunes

**Asignatura:** Seguridad Ofensiva · Máster en Ciberseguridad (KSchool / DKS)
**Sesión:** Ataques a servicios comunes · 2 horas (teoría + práctica)

> ⚠️ **Solo uso educativo.** Todos los servicios son **vulnerables a propósito** y
> corren dentro de una red Docker **aislada**. No lo expongas a ninguna red real.

## Idea del laboratorio

Una pequeña red con los servicios que te encuentras una y otra vez en una
auditoría (FTP, SSH, SMB, SNMP, HTTP, Redis, MySQL), cada uno con un fallo de
configuración típico. El alumno **enumera** la red, va **explotando servicio a
servicio** y, sobre todo, aprende a **encadenar** la información de uno para
entrar en el siguiente: el hilo conductor es la **reutilización de credenciales
y el movimiento lateral**.

Es un recorrido tipo CTF con 7 banderas (`FLAG{...}`):

```
nmap ──► FTP anónimo ──► SNMP (public) ──► SMB (sesión nula) ──► SSH (hydra)
                                                                      │
          MySQL (lateral) ◄── Panel web (cred. por defecto) ◄── Redis (sin auth)
```

Las herramientas pesadas (hydra, Metasploit, searchsploit, análisis de vulns)
**ya se han visto** en sesiones anteriores: aquí se usan como herramienta
conocida. Lo nuevo es **lo específico de cada servicio**.

## Estructura

```
lab-servicios-dks/
├── docker/
│   ├── docker-compose.yml        # los 7 servicios + atacante (perfil opcional)
│   ├── ftp/                      # vsftpd anónimo + bienvenida.txt (pista)
│   ├── ssh/                      # pista.txt del home de 'soporte'
│   ├── smb/publico/              # share invitado con credenciales.txt
│   ├── snmp/snmpd.conf           # comunidad 'public'
│   ├── mysql/init.sql            # tabla 'secretos' (flag final)
│   ├── web/panel.py              # panel con credenciales por defecto (stdlib)
│   └── atacante/Dockerfile       # Kali con el toolkit de la clase
├── diccionarios/claves.txt       # diccionario pequeño para hydra
├── soluciones/soluciones.md      # recorrido resuelto, comando a comando
├── GUION_CLASE_COMPLETO.md       # ⭐ TODO en orden: teoría + práctica (para dar la clase)
├── GUION_INSTRUCTOR.md           # guion de tiempos y notas para impartir
├── ENUNCIADO_PRACTICA.md         # enunciado para los alumnos
└── README.md
```

## Puesta en marcha (hazlo ANTES de clase)

```bash
cd lab-servicios-dks/docker
docker compose up -d          # levanta los 7 servicios vulnerables
docker compose ps             # comprueba que están 'running'
```

La primera vez descarga las imágenes base (unos cientos de MB). MySQL tarda
~20-30 s en terminar de inicializar la primera vez.

### Atacar

Dos opciones, **la red publica todos los puertos en `localhost` del host**:

**A) Desde tu propio Kali o la máquina host** (lo más rápido):
```bash
nmap -sV 127.0.0.1
```

**B) Desde el contenedor atacante** (Kali con todo instalado):
```bash
docker compose --profile atacante up -d --build   # 1ª vez descarga Kali (~2-3 GB)
docker compose exec atacante bash
# dentro: los servicios se ven por nombre (ftp, ssh, smb, snmp, redis, mysql, web)
nmap -sV ftp ssh smb mysql redis web
```

### Mapa de puertos (host)

| Servicio | Puerto host | Fallo                          |
|----------|-------------|--------------------------------|
| FTP      | 21/tcp      | acceso anónimo                 |
| SSH      | 22/tcp      | credencial débil / reutilizada |
| SMB      | 139,445/tcp | sesión nula, share invitado    |
| SNMP     | 161/udp     | comunidad `public`             |
| HTTP     | 8080/tcp    | credenciales por defecto       |
| Redis    | 6379/tcp    | sin autenticación              |
| MySQL    | 3306/tcp    | reutilización de credenciales  |

### Parar y limpiar
```bash
docker compose down            # para el laboratorio
docker compose --profile atacante down   # incluye el atacante
```

## Credenciales y banderas (validadas en contenedor)

| #  | Servicio | Dato clave                               | Bandera                                  |
|----|----------|------------------------------------------|------------------------------------------|
| 1  | FTP      | acceso anónimo → `bienvenida.txt`        | `FLAG{ftp_anonimo_dks}`                  |
| 2  | SNMP     | `public` → usuario `soporte` + pista SMB | `FLAG{snmp_public_dks}`                  |
| 3  | SMB      | share `publico` → `soporte:S0porte-DKS!` | `FLAG{smb_null_session_dks}`             |
| 4  | SSH      | hydra con el diccionario → shell         | `FLAG{ssh_acceso_dks}`                   |
| 5  | Redis    | `KEYS *` → `admin:Panel-DKS-2026`        | `FLAG{redis_sin_auth_dks}`               |
| 6  | HTTP     | panel con la credencial de Redis         | `FLAG{reutilizacion_credenciales_dks}`   |
| 7  | MySQL    | reutiliza `soporte` → tabla `secretos`   | `FLAG{mysql_lateral_dks}`                |

> **Idea pedagógica final:** la misma contraseña (`S0porte-DKS!`) abre SMB, SSH y
> MySQL. Ese es el verdadero riesgo: no un servicio roto, sino una credencial
> reutilizada que convierte un hallazgo en acceso a toda la red.

Consulta **GUION_CLASE_COMPLETO.md** para dar la clase y **ENUNCIADO_PRACTICA.md**
para repartir a los alumnos. Las soluciones comando a comando están en
**soluciones/soluciones.md**.
# lab-comun-services
