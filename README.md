☁️ Laboratorio 07: Despliegue Serverless en AWS

Este proyecto consiste en una aplicación web Serverless desplegada en la infraestructura de AWS Academy. La solución integra servicios de computación sin servidor (Lambda), bases de datos relacionales gestionadas (RDS MySQL) y consumo de APIs externas.

📋 Tabla de Contenidos

Objetivos del Proyecto

Arquitectura de la Solución

Estructura del Repositorio

Prerrequisitos

Guía de Despliegue (Paso a Paso)

1. Base de Datos (RDS)

2. Preparación del Paquete

3. Configuración de Lambda

Variables de Entorno

Capturas de Pantalla

🎯 Objetivos del Proyecto

El sistema cumple con los requerimientos funcionales del Laboratorio 07:

Módulo Financiero: Visualización en tiempo real del tipo de cambio (Dólar, Euro, Sol) consumiendo la API pública de ExchangeRate-API.

Módulo de Inventario: Catálogo vehicular con imágenes y precios, gestionado mediante una base de datos MySQL en AWS RDS.

🏗️ Arquitectura de la Solución

El sistema utiliza una arquitectura MVC (Modelo-Vista-Controlador) adaptada para entornos Serverless mediante el adaptador apig-wsgi.

Frontend: HTML5 / CSS3 (Renderizado por Jinja2).

Backend: Python Flask.

Base de Datos: Amazon RDS (MySQL 8.0).

Hosting/Compute: AWS Lambda (Function URL pública).

Conectividad: Driver PyMySQL + SQLAlchemy.

📂 Estructura del Repositorio

entrega_final_lab07/
│
├── app.py                   # Entry point: Configuración y Handler para Lambda
├── db.py                    # Inicialización de SQLAlchemy
├── db_schema.sql            # Script DDL/DML para inicializar la Base de Datos
│
├── controllers/             # Lógica de Negocio
│   ├── vehiculo_controller.py   # Gestión del inventario vehicular
│   └── cambio_controller.py     # Consumo de API externa de divisas
│
├── models/                  # Modelos de Datos (ORM)
│   └── vehiculo_model.py    # Definición de la tabla 'vehiculos_final'
│
├── templates/               # Vistas (HTML)
│   └── index.html           # Interfaz gráfica principal
│
└── static/                  # Recursos Estáticos
    └── img/                 # Imágenes de vehículos (.jpeg)


🛠 Prerrequisitos

Para replicar este despliegue se requiere:

Cuenta activa en AWS Academy.

Python 3.11 instalado localmente.

Cliente de Base de Datos (DBeaver, MySQL Workbench) para ejecutar scripts SQL.

🚀 Guía de Despliegue (Paso a Paso)

1. Base de Datos (RDS)

Navegar a AWS RDS > Databases > Create database.

Seleccionar MySQL > Dev/Test (Capa Gratuita).

Configuración de Red:

Public access: Yes (Requerido para conexión desde Lambda fuera de VPC).

VPC Security Group: Crear nuevo grupo (ej: lab07-sg).

Una vez creada, editar el Security Group para permitir tráfico en el puerto 3306 desde 0.0.0.0/0.

Conectarse a la instancia y ejecutar el script db_schema.sql para crear la estructura y datos iniciales.

2. Preparación del Paquete

Debido a que AWS Lambda opera en Linux, las dependencias deben ser compatibles con dicha plataforma (manylinux).

Comando de instalación de dependencias:
Desde la raíz del proyecto, ejecutar:

pip install --platform manylinux2014_x86_64 \
--target . \
--implementation cp \
--python-version 3.11 \
--only-binary=:all: \
--upgrade flask flask-sqlalchemy pymysql apig-wsgi requests


Nota: Tras la instalación, seleccionar todos los archivos y carpetas del proyecto y comprimirlos en un archivo deploy.zip. No comprimir la carpeta raíz, sino el contenido.

3. Configuración de Lambda

Crear una función Lambda con Runtime Python 3.11.

Subir el archivo deploy.zip.

En Runtime settings, establecer el Handler a: app.lambda_handler.

En General configuration, aumentar el Timeout a 30 segundos.

Habilitar Function URL con Auth Type NONE y activar CORS.

🔑 Variables de Entorno

Para conectar la función Lambda con RDS, configure las siguientes variables en el apartado Configuration > Environment variables:

Clave

Valor (Ejemplo)

Descripción

DB_HOST

lab-db.cw...us-east-1.rds.amazonaws.com

Endpoint de la instancia RDS

DB_USER

admin

Usuario maestro de la BD

DB_PASS

********

Contraseña de la BD

DB_NAME

lab_db

Nombre de la base de datos

📸 Capturas de Pantalla

Se recomienda adjuntar aquí las capturas de pantalla requeridas por el laboratorio:

Panel de Tipo de Cambio: Evidencia del consumo de API externa.

Catálogo Vehicular: Evidencia de lectura desde RDS y renderizado de imágenes.

Autor: [Tu Nombre Aquí]

Curso: Desarrollo de Soluciones en la Nube

Fecha: Noviembre 2025# Lab07
