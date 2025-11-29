# Proyecto Final Automation Testing

Proyecto de Automatización de Pruebas – Selenium + Python + Pytest
 Propósito del Proyecto

Este proyecto tiene como objetivo automatizar pruebas funcionales de una aplicación web utilizando Python, Selenium WebDriver y Pytest.
Incluye un framework estructurado para ejecutar casos de prueba UI, reportes automáticos y un workflow básico para CI con GitHub Actions.

El propósito general es:

Validar el correcto funcionamiento de flujos críticos.

Facilitar la ejecución repetitiva de pruebas manuales.

Estandarizar una estructura clara de automatización para escalar en el futuro.

 Tecnologías Utilizadas

Python 3.10+

Selenium WebDriver

Pytest

Pytest-HTML (generación de reportes)

WebDriver Manager (descarga automática de drivers)

GitHub Actions (CI/CD para ejecución automática en cada push)

 Estructura del Proyecto
proyecto-final-automation-testing-malena-ayala/
│
├── pages/                  # Page Objects para cada página
│   ├── base_page.py
│   └── home_page.py
│
├── tests/                  # Casos de prueba organizados por módulo
│   ├── test_home.py
│   └── conftest.py         # Fixtures compartidas (driver, configs)
│
├── utils/                  # Funciones auxiliares
│   └── helpers.py
│
├── reports/                # Carpeta opcional para reportes HTML
│
├── requirements.txt        # Dependencias del proyecto
│
├── README.md               # Este archivo
│
└── .github/
    └── workflows/
        └── tests.yml       # Ejecución automática de tests en GitHub Actions

 Instalación de Dependencias
 Crear entorno virtual (opcional pero recomendado)

Linux/MacOS

python3 -m venv venv
source venv/bin/activate


Windows

python -m venv venv
venv\Scripts\activate

 Instalar dependencias
pip install -r requirements.txt

 ¿Cómo ejecutar las pruebas?
Ejecutar todos los tests
pytest

Ejecutar pruebas con reporte HTML
pytest --html=report.html --self-contained-html



