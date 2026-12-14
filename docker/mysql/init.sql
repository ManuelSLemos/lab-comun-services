-- Inicializacion de la base de datos del laboratorio DKS
-- El usuario 'soporte' reutiliza la MISMA contrasena que SSH/SMB
-- (movimiento lateral por reutilizacion de credenciales).

CREATE DATABASE IF NOT EXISTS dks;
USE dks;

CREATE TABLE IF NOT EXISTS secretos (
    id      INT PRIMARY KEY AUTO_INCREMENT,
    clave   VARCHAR(64),
    valor   VARCHAR(255)
);

INSERT INTO secretos (clave, valor) VALUES
    ('nota',        'Base de datos interna de DKS - mantenimiento'),
    ('flag_final',  'FLAG{mysql_lateral_dks}'),
    ('objetivo',    'Has encadenado FTP -> SNMP -> SMB -> SSH -> Redis -> Web -> MySQL. Fin del laboratorio.');

-- El usuario soporte (definido por variables de entorno) puede leer la BD.
GRANT ALL PRIVILEGES ON dks.* TO 'soporte'@'%';
FLUSH PRIVILEGES;
