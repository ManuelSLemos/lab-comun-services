# Práctica — Ataques a servicios comunes

**Máster en Ciberseguridad · KSchool / DKS · Seguridad Ofensiva**

> ⚠️ Entorno de laboratorio aislado y autorizado. Todo lo que hagas aquí es
> ilegal contra sistemas de terceros sin permiso por escrito.

## Escenario

Te han encargado una auditoría interna de un pequeño servidor de la empresa
**DKS**. Está expuesto en `127.0.0.1` (o, desde el contenedor atacante, con los
nombres `ftp`, `ssh`, `smb`, `snmp`, `redis`, `mysql`, `web`). No tienes
credenciales de partida: solo acceso de red.

Tu objetivo es **entrar lo más adentro posible** encadenando los fallos de cada
servicio. Hay **7 banderas** `FLAG{...}`. La última está en la base de datos.

## Punto de partida

```bash
# ¿Está vivo el laboratorio?
nmap -sV 127.0.0.1
```

## Tareas

1. **Enumeración.** Identifica todos los servicios y sus versiones. ¿Cuáles son
   TCP y cuál es UDP? Apunta la línea de ataque de cada uno.

2. **FTP.** Hay un servicio que no pide contraseña a cualquiera. Entra y
   consigue el aviso de mantenimiento. → `FLAG 1`. ¿A qué dos servicios te
   remite?

3. **SNMP.** El servidor "habla" sin autenticarse si usas la comunidad
   correcta. Enumera su información de sistema. ¿Qué **nombre de usuario** se
   filtra? ¿Qué pista aparece? → `FLAG 2`.

4. **SMB.** Lista los recursos compartidos **sin credenciales** (sesión nula).
   Entra al share de invitado y recupera el fichero. Anota la credencial. →
   `FLAG 3`. El fichero avisa: ¿dónde más vale esa contraseña?

5. **SSH.** Consigue acceso con shell al servidor. Puedes:
   - usar **hydra** con el diccionario `diccionarios/claves.txt`, o
   - **reutilizar** la credencial que ya tienes del SMB.
   Lee el fichero del *home*. → `FLAG 4`. ¿A qué servicio te manda ahora?

6. **Redis.** Está abierto sin contraseña. Lista sus claves y extrae lo que
   guarda. → `FLAG 5`. ¿Qué credenciales encuentras y para qué sirven?

7. **Panel web.** Entra en el panel de administración con las credenciales que
   acabas de sacar de Redis. → `FLAG 6`. ¿Cuál es el último objetivo?

8. **MySQL.** Entra en la base de datos **reutilizando** la cuenta de soporte y
   lee la tabla de secretos. → `FLAG 7` (bandera final).

## Entrega

- Las **7 banderas** en orden.
- Para cada servicio: el **comando** que usaste y **qué fallo de configuración**
  lo hizo posible.
- Una frase de **remediación** por servicio (cómo lo habrías evitado).
- **Pregunta de cierre:** ¿cuántos servicios distintos abrió la misma
  contraseña? ¿Por qué es ese el hallazgo más grave de toda la auditoría?

## Ampliación (opcional)

- Repite las enumeraciones con **módulos `auxiliary` de Metasploit** en vez de
  las herramientas sueltas.
- Con `searchsploit`, busca exploits públicos para las versiones detectadas y
  razona cómo pasarías de "versión vulnerable" a ejecución de código.
- Explica la diferencia entre **fuerza bruta** y **password spraying** y cuándo
  usarías cada una.
