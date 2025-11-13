CREATE TABLE registros (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    direccion VARCHAR(50),
    telefono VARCHAR(20),
    correo VARCHAR(100) NOT NULL,
    mensaje TEXT (200)
);