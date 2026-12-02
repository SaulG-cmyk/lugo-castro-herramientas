# Lugo Castro Herramientas — Sistema web

Sitio para **Lugo Castro Herramientas S.A. de C.V.**, distribuidor de herramienta profesional, abrasivos, medición y maquinaria en México.

**Sitio desplegado:** https://luar.pythonanywhere.com/

El proyecto incluye un **frontend** (HTML/CSS/JS sin frameworks) y un **backend** en Flask + SQLite para productos, cotizaciones y panel de administración.

## Estructura

```
frontend/                 Sitio web
├── index.html            Inicio
├── catalogo.html         Catálogo de productos
├── marcas.html           Marcas distribuidas
├── catalogos.html        Biblioteca de catálogos PDF
├── cotizar.html          Cotizador
├── contacto.html         Contacto
├── login.html            Acceso administrador
├── admin.html            Panel de cotizaciones
├── css/estilos.css       Sistema de diseño
├── js/main.js            Datos, carrito, filtros y llamadas a API
└── assets/               Logos y portadas de catálogo

backend/                  API y base de datos
├── app.py                Servidor Flask y endpoints
├── database.py           Crea esquema e importa productos/marcas
├── requirements.txt      Dependencias Python
├── .env.example          Variables de entorno
└── README.md             Instrucciones del backend

Proyecto/                 Definición del proyecto
Logos/, LogosLugo/        Logos originales
Catalogos/                PDFs (no versionados; ver nota)
```
