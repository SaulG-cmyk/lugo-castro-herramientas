# Lugo Castro Herramientas — Sistema web

Propuesta de sitio para **Lugo Castro Herramientas S.A. de C.V.**, distribuidor de herramienta profesional, abrasivos, medición y maquinaria en México.

El objetivo es mostrar productos y marcas, y permitir armar una cotización en línea. El frontend es estático (HTML, CSS y JavaScript sin frameworks); la cotización se guarda en `localStorage` mientras se navega.

## Estructura

```
frontend/                 Sitio completo
├── index.html            Inicio
├── catalogo.html         Catálogo de productos
├── marcas.html           Marcas distribuidas
├── catalogos.html        Biblioteca de catálogos PDF
├── cotizar.html          Cotizador
├── contacto.html         Contacto
├── css/estilos.css       Sistema de diseño
├── js/main.js            Datos, iconos, carrito y filtros
└── assets/               Logos y portadas de catálogo

Proyecto/                 Documento de definición del proyecto
Logos/, LogosLugo/        Logos originales
Catalogos/                PDFs (no versionados; ver nota)
```

## Cómo ejecutarlo

Desde la raíz del repositorio:

```powershell
python -m http.server 8000
```

Abre `http://localhost:8000/frontend/`. También puedes abrir `frontend/index.html` directamente.

## Nota sobre los catálogos PDF

La carpeta `Catalogos/` está en `.gitignore` porque pesa ~865 MB y uno de los archivos supera el límite de 100 MB de GitHub. Para probar los enlaces a PDF:

1. Descarga la carpeta `Catalogos/` desde el Drive/OneDrive del equipo.
2. Colócala en la raíz del repositorio, junto a `frontend/`.
3. Conserva los nombres de archivo; las rutas están definidas en `frontend/js/main.js`.

Si el equipo necesita versionar los PDF, hay que usar Git LFS o un almacenamiento externo. No se recomienda commitearlos directamente.

## Trabajo en equipo

- `main` se mantiene estable.
- Crear una rama por cambio: `git switch -c feature/cotizador-backend`.
- Abrir un pull request antes de integrar.
- No subir `*.zip`, `tmp/`, `.env` ni la carpeta `Catalogos/`.

## Pendientes principales

- Conectar la lista real de productos y precios.
- Backend para guardar y enviar cotizaciones.
- Publicación en Neubox, dominio y HTTPS.
- Aviso de privacidad y datos de contacto definitivos.

Más detalles en `frontend/README.md`.
