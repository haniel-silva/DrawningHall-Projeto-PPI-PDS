SQL
CREATE DATABASE IF NOT EXISTS drawninghall_db;
USE drawninghall_db;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(80) NOT NULL UNIQUE,
    senha VARCHAR(120) NOT NULL,
    foto_perfil LONGTEXT NULL
);

CREATE TABLE IF NOT EXISTS desenhos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(100) NOT NULL,
    autor VARCHAR(80) NOT NULL,
    imagem LONGTEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS seguidores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    seguidor VARCHAR(80) NOT NULL,
    seguido VARCHAR(80) NOT NULL,
    UNIQUE KEY unique_seguimento (seguidor, seguido)
);