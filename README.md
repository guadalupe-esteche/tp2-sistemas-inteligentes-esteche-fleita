# Sistema Experto para Diagnostico Preliminar de Dengue

Trabajo Practico Nro. 2 de la materia Sistemas Inteligentes.

Autores: Esteche Guadalupe y Fleita Dana.

## Descripcion

Este proyecto implementa un sistema experto basado en reglas para realizar un diagnostico preliminar de dengue a partir de sintomas ingresados por el usuario.

El sistema utiliza IA simbolica con encadenamiento hacia adelante (*forward chaining*) para inferir conclusiones intermedias y finales. Ademas, muestra la cadena de razonamiento con las reglas disparadas para que el resultado sea explicable.

> Importante: esta herramienta tiene fines academicos y no reemplaza el diagnostico medico profesional.

## Funcionalidades

- Recoleccion de sintomas mediante interfaz web con Streamlit.
- Motor de inferencia basado en reglas.
- Clasificacion del caso segun el patron detectado:
  - Sin patron de dengue.
  - Posible dengue.
  - Dengue clasico.
  - Dengue con senales de alarma.
  - Dengue grave.
- Visualizacion de la cadena de razonamiento.
- Version alternativa por consola.

## Estructura del proyecto

```text
.
|-- app_dengue.py
|-- sistema_experto_dengue.py
|-- README.md
`-- .gitignore
```

## Requisitos

- Python 3.10 o superior.
- Streamlit.

## Instalacion

1. Clonar el repositorio:

```bash
git clone <url-del-repositorio>
cd <nombre-del-repositorio>
```

2. Crear y activar un entorno virtual:

```bash
python -m venv .venv
```

En Windows:

```bash
.venv\Scripts\activate
```

En Linux/macOS:

```bash
source .venv/bin/activate
```

3. Instalar dependencias:

```bash
pip install streamlit
```

## Ejecucion

Para iniciar la interfaz web:

```bash
streamlit run app_dengue.py
```

Tambien se puede ejecutar la version por consola:

```bash
python sistema_experto_dengue.py
```

## Como funciona

La base de conocimiento define sintomas y reglas de inferencia. El motor recibe los sintomas marcados por el usuario como hechos iniciales y evalua las reglas hasta llegar a un punto fijo, es decir, hasta que no puedan derivarse nuevos hechos.

Luego se selecciona el diagnostico de mayor prioridad:

1. Dengue grave.
2. Dengue con senales de alarma.
3. Dengue clasico.
4. Posible dengue.
5. Sin patron de dengue.

## Archivos principales

- `sistema_experto_dengue.py`: contiene la base de conocimiento, el motor de inferencia y la interfaz por consola.
- `app_dengue.py`: contiene la interfaz web desarrollada con Streamlit.

## Aviso academico

El resultado entregado por el sistema es orientativo y forma parte de un trabajo academico sobre sistemas expertos. Ante sintomas compatibles con dengue, se debe consultar a un profesional de la salud.
