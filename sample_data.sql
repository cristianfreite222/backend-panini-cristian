-- CONFEDERACIONES
INSERT INTO confederacion (nombre) VALUES ('CONMEBOL');
INSERT INTO confederacion (nombre) VALUES ('UEFA');
INSERT INTO confederacion (nombre) VALUES ('CONCACAF');

-- CIUDADES
INSERT INTO ciudad (nombre) VALUES ('Bogotá');
INSERT INTO ciudad (nombre) VALUES ('Madrid');

-- TIPOS
INSERT INTO tipo (nombre) VALUES ('Fuego');
INSERT INTO tipo (nombre) VALUES ('Agua');

-- CARTAS
INSERT INTO carta (nombre, tipo_id, nivel_poder, ciudad_id, url_imagen)
VALUES ('Dragón Solar', 1, 95, 1, 'https://ejemplo.com/dragon.jpg');
INSERT INTO carta (nombre, tipo_id, nivel_poder, ciudad_id, url_imagen)
VALUES ('Sirena Azul', 2, 78, 2, 'https://ejemplo.com/sirena.jpg');

-- EQUIPOS
INSERT INTO equipo (pais, confederacion_id, veces_campeon_mundial, url_escudo)
VALUES ('Colombia', 1, 0, 'https://ejemplo.com/col.png');
INSERT INTO equipo (pais, confederacion_id, veces_campeon_mundial, url_escudo)
VALUES ('Brasil', 1, 5, 'https://ejemplo.com/bra.png');

-- JUGADORES
INSERT INTO jugador (nombre, edad, equipo_id, url_imagen, regate, velocidad, control_balon, pase, disparo)
VALUES ('Juan Pérez', 24, 1, 'https://ejemplo.com/juan.png', 80, 85, 82, 70, 76);
