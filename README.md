# API REST de Tareas con Flask

Trabajo práctico de la materia **Aplicaciones Cloud Nativas** correspondiente a la Unidad 1: entorno de ejecución, API REST, HTTP, JSON y prueba de servicios.

## Descripción

Este proyecto implementa una API REST mínima desarrollada con Python y Flask.  
La API permite gestionar una lista de tareas en memoria mediante operaciones HTTP básicas.

## Tecnologías utilizadas

- Python 3
- Flask
- pip
- venv
- Postman
- Git y GitHub

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/tareas` | Obtiene todas las tareas |
| GET | `/tareas/<id>` | Obtiene una tarea por ID |
| POST | `/tareas` | Crea una nueva tarea |
| PUT | `/tareas/<id>` | Actualiza una tarea existente |
| DELETE | `/tareas/<id>` | Elimina una tarea existente |

## Instalación y ejecución

Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
cd api-tareas-flask
