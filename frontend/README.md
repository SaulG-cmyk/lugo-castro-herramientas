# Lugo Castro Herramientas — Propuesta de frontend

Sitio estático de seis páginas para **Lugo Castro Herramientas S.A. de C.V.**, distribuidor de herramienta profesional, abrasivos, medición y maquinaria en México.

La propuesta parte del proyecto original y de los catálogos PDF de cada marca. No requiere build, dependencias ni backend: HTML, CSS y JavaScript sin frameworks.

## Cómo verlo

**Opción recomendada (catálogos PDF funcionando):** desde la raíz del proyecto, levanta un servidor y abre el sitio.

```powershell
python -m http.server 8000
```

Luego entra a `http://localhost:8000/frontend/`.

**Opción rápida:** abre `frontend/index.html` directamente en el navegador. Los PDF también abren porque los enlaces usan rutas relativas a `../Catalogos/`.

> **Importante:** si sirves únicamente la carpeta `frontend/` (por ejemplo `python -m http.server` dentro de ella), las portadas y el sitio funcionan, pero los enlaces a los PDF apuntan fuera de la raíz web y devolverán 404. Para producción, mueve `Catalogos/` dentro del sitio o ajusta las rutas en `js/main.js`.

## Páginas

| Archivo | Contenido |
| --- | --- |
| `index.html` | Hero, marcas, categorías, productos destacados, manifiesto, biblioteca de catálogos y proceso de cotización. |
| `catalogo.html` | Catálogo de 16 productos con búsqueda, filtro por categoría, orden y botón “Agregar”. Acepta `?cat=` y `?q=`. |
| `marcas.html` | Las 18 marcas distribuidas, con enlace a su catálogo. |
| `catalogos.html` | Biblioteca de los 18 catálogos PDF con portadas reales. |
| `cotizar.html` | Formulario de cotización y resumen editable de la lista. |
| `contacto.html` | Datos de contacto, horario y formulario de mensaje. |

## Dirección de arte

- **Paleta:** marfil (`#f5f2ec`), tinta casi negra (`#171512`), rojo de marca (`#b4121b`), grises cálidos.
- **Tipografía:** *Instrument Sans* para texto y *Instrument Serif* en cursiva para énfasis editorial. Cargadas desde Google Fonts; si no hay red, el sitio cae a Segoe UI / Georgia.
- **Estructura:** retícula amplia, hairlines de 1 px, radios de 2 px, numeración de secciones (`01 — CATÁLOGO`) y mucho aire.
- **Imágenes:** portadas reales de los catálogos y la marca de sierra recortada en `assets/logo-marca.png`.
- **Iconos de producto:** SVG de trazo fino dibujados a mano en `js/main.js`, no fotos de stock. Mantienen el catálogo coherente y ligero.
- **Movimiento:** aparición suave al hacer scroll, respetando `prefers-reduced-motion`.

## Datos y cotización

- Productos y catálogos viven en `js/main.js` (`PRODUCTOS` y `CATALOGOS`). Para cambiar precios, nombres o PDFs, edita esos arreglos.
- La lista de cotización se guarda en `localStorage` con la clave `lugocastro_carrito`, por lo que sobrevive a la navegación entre páginas.
- Los formularios de cotización y contacto son **demostrativos**: validan y muestran un aviso, pero no envían correo. Para conectarlos, reemplaza el `submit` en `js/main.js` por un `fetch` a tu endpoint o servicio de formularios.
- Los precios son de lista y se muestran como referencia; el sitio aclara que están sujetos a confirmación.

## Estructura

```
frontend/
├── index.html
├── catalogo.html
├── marcas.html
├── catalogos.html
├── cotizar.html
├── contacto.html
├── css/estilos.css      # sistema de diseño completo y responsive
├── js/main.js           # datos, iconos SVG, carrito, filtros y formularios
└── assets/
    ├── logo-marca.png   # marca de sierra con fondo transparente
    ├── logo.png
    └── catalogos/       # 18 portadas de catálogo
```

## Siguientes pasos sugeridos

1. Mover los PDF a la raíz web y definir nombres de archivo sin espacios ni acentos.
2. Conectar los formularios a un correo o CRM.
3. Sustituir los iconos por fotografías recortadas de producto cuando estén disponibles.
4. Añadir analítica y metadatos Open Graph por página.
