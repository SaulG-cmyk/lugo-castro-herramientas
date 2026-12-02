
/* ============================================================
   LUGO CASTRO HERRAMIENTAS — datos e interacciones
   ============================================================ */

/* ---------- Catálogos ---------- */
const CATALOGOS = [
  { slug: "austromex", marca: "Austromex", titulo: "Abrasivos y discos", desc: "Discos de corte, desbaste y lijas profesionales.", pdf: "../Catalogos/CatalogoAustromex_2026%20(2).pdf" },
  { slug: "bondhus", marca: "Bondhus", titulo: "Llaves Allen", desc: "Herramienta hexagonal de alta resistencia.", pdf: "../Catalogos/catalogo%20bondhus%201.pdf" },
  { slug: "cleveland", marca: "Cleveland", titulo: "Herramienta de corte", desc: "Brocas, machuelos y herramientas de precisión.", pdf: "../Catalogos/Cleveland.pdf" },
  { slug: "dong-cheng", marca: "Dong Cheng", titulo: "Herramienta eléctrica", desc: "Taladros, esmeriles y equipo profesional.", pdf: "../Catalogos/DONG%20CHENG.pdf" },
  { slug: "greenfield", marca: "Greenfield", titulo: "Roscado", desc: "Machuelos, terrajas y herramientas de roscado.", pdf: "../Catalogos/greenfield.pdf" },
  { slug: "loctite", marca: "Loctite", titulo: "Adhesivos y selladores", desc: "Fijadores de roscas, silicones y adhesivos.", pdf: "../Catalogos/LOCTITE.pdf" },
  { slug: "royco", marca: "Royco", titulo: "Lubricantes", desc: "Grasas y lubricantes industriales.", pdf: "../Catalogos/Royco.pdf" },
  { slug: "sola", marca: "Sola", titulo: "Medición", desc: "Cintas, niveles y calibradores de precisión.", pdf: "../Catalogos/CatalogoSola20163.pdf" },
  { slug: "young-bros", marca: "Young Bros", titulo: "Marcado de acero", desc: "Sellos, punzones y marcado industrial.", pdf: "../Catalogos/YoungBrosCatalogo1.pdf" },
  { slug: "promocionales", marca: "Promocionales", titulo: "Artículos promocionales", desc: "Productos promocionales para tu negocio.", pdf: "../Catalogos/26-PROMOCIONALES.pdf" },
  { slug: "maquinaria", marca: "Maquinaria", titulo: "Maquinaria industrial", desc: "Equipo para taller, obra e industria.", pdf: "../Catalogos/MAQUINARIA.pdf" },
  { slug: "ferreteria", marca: "Ferretería", titulo: "Ferretería en general", desc: "Surtido completo para ferretería.", pdf: "../Catalogos/Ferreteria.pdf" },
  { slug: "medicion-y-trazo", marca: "Medición y trazo", titulo: "Medición y trazado", desc: "Herramientas de medición y trazo.", pdf: "../Catalogos/11-HERRAMIENTA%20DE%20MEDICI%C3%93N%20Y%20TRAZADO%20(1).pdf" },
  { slug: "baleros-y-chumaceras", marca: "Baleros y chumaceras", titulo: "Baleros y chumaceras", desc: "Rodamientos industriales y accesorios.", pdf: "../Catalogos/Balerosychumaceras.pdf" },
  { slug: "herramienta-manual-electrica", marca: "Herramienta manual y eléctrica", titulo: "Hta. manual y eléctrica", desc: "Herramienta manual y eléctrica variada.", pdf: "../Catalogos/Hta%20manual%20y%20aut.pdf" },
  { slug: "abrasivos", marca: "Abrasivos", titulo: "Línea de abrasivos", desc: "Discos, lijas y materiales abrasivos.", pdf: "../Catalogos/Abrasivos.pdf" },
  { slug: "carga-y-rodajas", marca: "Carga y rodajas", titulo: "Carga y rodajas", desc: "Ruedas, castores y elementos de carga.", pdf: "../Catalogos/Cargayrodajas.pdf" },
  { slug: "cd255", marca: "CDP255", titulo: "Catálogo CDP255", desc: "Catálogo general de producto.", pdf: "../Catalogos/CDP255-5.pdf" }
];

/* ---------- Productos ---------- */
const PRODUCTOS = [
  { id: 1, nombre: "Juego de llaves combinadas 25 pzas", cat: "Herramienta manual", marca: "Austromex", precio: 1890, icono: "llaves", destacado: true },
  { id: 2, nombre: "Taladro inalámbrico 20V", cat: "Herramienta eléctrica", marca: "Dong Cheng", precio: 2450, icono: "taladro", destacado: false },
  { id: 3, nombre: "Cinta métrica 8 m profesional", cat: "Medición y trazo", marca: "Sola", precio: 320, icono: "cinta", destacado: false },
  { id: 4, nombre: "Disco de corte 4-1/2\" para metal", cat: "Abrasivos", marca: "Austromex", precio: 45, icono: "disco", destacado: true },
  { id: 5, nombre: "Llave Allen milimétrica (juego)", cat: "Herramienta manual", marca: "Bondhus", precio: 540, icono: "allen", destacado: false },
  { id: 6, nombre: "Balero 6203-2RS", cat: "Baleros y chumaceras", marca: "Cleveland", precio: 95, icono: "balero", destacado: true },
  { id: 7, nombre: "Fijador de roscas Loctite 243", cat: "Adhesivos y fijación", marca: "Loctite", precio: 185, icono: "loctite", destacado: false },
  { id: 8, nombre: "Rotomartillo SDS-Plus 800 W", cat: "Maquinaria", marca: "Dong Cheng", precio: 3190, icono: "roto", destacado: true },
  { id: 9, nombre: "Esmeril angular 4-1/2\" 850 W", cat: "Herramienta eléctrica", marca: "Dong Cheng", precio: 1450, icono: "esmeril", destacado: false },
  { id: 10, nombre: "Desarmador plano / phillips 8 pzas", cat: "Herramienta manual", marca: "Cleveland", precio: 420, icono: "desarmador", destacado: false },
  { id: 11, nombre: "Nivel de aluminio 24\"", cat: "Medición y trazo", marca: "Sola", precio: 380, icono: "nivel", destacado: false },
  { id: 12, nombre: "Lija para agua (paquete 10 pzas)", cat: "Abrasivos", marca: "Austromex", precio: 60, icono: "lija", destacado: false },
  { id: 13, nombre: "Chumacera de piso UCP204", cat: "Baleros y chumaceras", marca: "Cleveland", precio: 310, icono: "chumacera", destacado: false },
  { id: 14, nombre: "Rueda giratoria 4\" con freno", cat: "Carga y rodajas", marca: "Carga y rodajas", precio: 140, icono: "rueda", destacado: false },
  { id: 15, nombre: "Silicón sellador transparente", cat: "Adhesivos y fijación", marca: "Loctite", precio: 95, icono: "silicone", destacado: false },
  { id: 16, nombre: "Sierra circular 7-1/4\" 1400 W", cat: "Maquinaria", marca: "Dong Cheng", precio: 2350, icono: "sierra", destacado: false }
];

/* ---------- Iconos técnicos ---------- */
const TRAZO = 'fill="none" stroke="currentColor" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round"';

const ICONOS = {
  llaves: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M30.5 8.5a8.2 8.2 0 0 0-8 10.3L9.6 31.7a3.6 3.6 0 0 0 5.1 5.1L27.6 23.9a8.2 8.2 0 0 0 10.3-8l-5 5-4.8-4.8 5-5a8.2 8.2 0 0 0-2.6-2.6Z"/><path d="m13.2 35.2-1.1 1.1"/></svg>`,
  taladro: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M7 15h16v9H7z"/><path d="M23 17h9l4 1.5v3L32 23h-9"/><path d="M36 18.5h7M40 16.5v4"/><path d="M11 24v12h6V24"/><path d="M7 19H4v4h3"/></svg>`,
  cinta: `<svg viewBox="0 0 48 48" ${TRAZO}><rect x="6.5" y="15" width="24" height="16" rx="2.5"/><circle cx="14.5" cy="23" r="3.2"/><path d="M30.5 19.5h10l-2.5-6M30.5 23.5h8M30.5 27.5h10l-2.5 6M6.5 20.5v5"/></svg>`,
  disco: `<svg viewBox="0 0 48 48" ${TRAZO}><circle cx="24" cy="24" r="15"/><circle cx="24" cy="24" r="3.2"/><path d="M24 9v5.5M24 33.5V39M9 24h5.5M33.5 24H39M13.4 13.4l3.9 3.9M30.7 30.7l3.9 3.9M34.6 13.4l-3.9 3.9M17.3 30.7l-3.9 3.9"/></svg>`,
  allen: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M15.5 9h9v24a3.5 3.5 0 0 0 3.5 3.5h9.5V41H28a10 10 0 0 1-10-10V9Z"/><path d="M15.5 9h9M15.5 41H28"/></svg>`,
  balero: `<svg viewBox="0 0 48 48" ${TRAZO}><circle cx="24" cy="24" r="16"/><circle cx="24" cy="24" r="10"/><circle cx="24" cy="24" r="3.6"/><circle cx="24" cy="14" r="2.2"/><circle cx="24" cy="34" r="2.2"/><circle cx="14" cy="24" r="2.2"/><circle cx="34" cy="24" r="2.2"/></svg>`,
  loctite: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M19 8h10v7l4.5 5v17a3 3 0 0 1-3 3h-13a3 3 0 0 1-3-3V20L19 15V8Z"/><path d="M19 8h10M18 25h12M21 36h6"/></svg>`,
  roto: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M6 17h17v9H6z"/><path d="M23 19h10v5H23zM33 20h8"/><path d="M10 26v10h6V26"/><path d="M12 17v-4h7v4"/><path d="M25 17v-4h5"/></svg>`,
  esmeril: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M5 18h15v10H5z"/><path d="M20 21l5-3 5 3v5l-5 3-5-3M9 18v-5h6"/><circle cx="36.5" cy="24" r="6.5"/><path d="M36.5 14.5v3M36.5 30.5v3M27 24h3M43 24h3"/></svg>`,
  desarmador: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="m29 7 12 12-4.5 4.5-12-12L29 7Z"/><path d="M24.5 16.5 9 32l7 7 15.5-15.5M12 35l-5 5M29 7l4 4"/></svg>`,
  nivel: `<svg viewBox="0 0 48 48" ${TRAZO}><rect x="4" y="17" width="40" height="14" rx="2"/><circle cx="24" cy="24" r="3.2"/><path d="M11 20.5v7M37 20.5v7M16.5 20.5v7M31.5 20.5v7"/></svg>`,
  lija: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M7 18h34v14H7z"/><path d="M7 22.7h34M7 27.3h34M12 18l2.5-5M21 18l2.5-5M30 18l2.5-5"/></svg>`,
  chumacera: `<svg viewBox="0 0 48 48" ${TRAZO}><circle cx="24" cy="18" r="8.5"/><circle cx="24" cy="18" r="3.2"/><path d="M9 38h30M13 26.5V38M35 26.5V38M18.5 26.5V38M29.5 26.5V38"/></svg>`,
  rueda: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M17 8h14v6H17z"/><path d="M13 14h22l-3 9H16l-3-9Z"/><circle cx="24" cy="32.5" r="8"/><circle cx="24" cy="32.5" r="2"/><path d="M24 24.5v-1.5"/></svg>`,
  silicone: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M20 12V5h8v7"/><path d="M17 12h14v7l3 4v16a3 3 0 0 1-3 3H17a3 3 0 0 1-3-3V23l3-4v-7Z"/><path d="M14 28h20M24 38v6"/></svg>`,
  sierra: `<svg viewBox="0 0 48 48" ${TRAZO}><path d="M8 22h16l8-8 8 8v9H8z"/><circle cx="18" cy="31" r="7"/><circle cx="18" cy="31" r="2"/><path d="M24 14h9v5M8 31h-3"/></svg>`
};

/* ---------- Marcas ---------- */
const MARCAS = [
  { nombre: "Austromex", desc: "Abrasivos, discos de corte y desbaste." },
  { nombre: "Bondhus", desc: "Llaves Allen y herramienta hexagonal." },
  { nombre: "Cleveland", desc: "Brocas, machuelos y herramienta de corte." },
  { nombre: "Dong Cheng", desc: "Herramienta eléctrica profesional." },
  { nombre: "Greenfield", desc: "Machuelos y herramientas de roscado." },
  { nombre: "Loctite", desc: "Adhesivos, selladores y fijadores de roscas." },
  { nombre: "Royco", desc: "Lubricantes y grasas industriales." },
  { nombre: "Sola", desc: "Instrumentos de medición y trazo." },
  { nombre: "Young Bros", desc: "Sellos, punzones y marcado de acero." },
  { nombre: "Promocionales", desc: "Artículos promocionales para tu negocio." },
  { nombre: "Maquinaria", desc: "Equipo y maquinaria industrial." },
  { nombre: "Ferretería", desc: "Surtido general para ferretería." },
  { nombre: "Medición y trazo", desc: "Herramientas de medición y trazado." },
  { nombre: "Baleros y chumaceras", desc: "Rodamientos industriales." },
  { nombre: "Carga y rodajas", desc: "Ruedas y elementos de carga." }
];

/* ---------- Carrito / cotización ---------- */
const CLAVE_CARRITO = "lugocastro_carrito";
let carrito = leerCarrito();

function leerCarrito() {
  try {
    const raw = localStorage.getItem(CLAVE_CARRITO);
    const datos = raw ? JSON.parse(raw) : [];
    return Array.isArray(datos) ? datos : [];
  } catch {
    return [];
  }
}

function guardarCarrito() {
  try {
    localStorage.setItem(CLAVE_CARRITO, JSON.stringify(carrito));
  } catch {}
}

function precio(n) {
  return "$" + Number(n).toLocaleString("es-MX");
}

function agregarAlCarrito(precioUnitario, nombre, marca) {
  const item = carrito.find(i =>
    i.nombre === nombre && i.marca === marca
  );

  if (item) {
    item.cantidad++;
  } else {
    carrito.push({
      nombre,
      marca,
      precio: precioUnitario,
      cantidad: 1
    });
  }

  guardarCarrito();
  renderCarrito();
  actualizarContador();
}

function cambiarCantidad(idx, delta) {
  if (!carrito[idx]) return;

  carrito[idx].cantidad += delta;

  if (carrito[idx].cantidad <= 0) {
    carrito.splice(idx, 1);
  }

  guardarCarrito();
  renderCarrito();
  actualizarContador();
}

function quitarItem(idx) {
  carrito.splice(idx, 1);
  guardarCarrito();
  renderCarrito();
  actualizarContador();
}

function totalCarrito() {
  return carrito.reduce((s, i) => s + i.precio * i.cantidad, 0);
}

function renderCarrito() {
  const cont = document.getElementById("lineasCotizacion");
  const totalEl = document.getElementById("totalCotizacion");
  const countEl = document.getElementById("quoteCount");

  if (!cont) return;

  if (carrito.length === 0) {
    cont.innerHTML = `<div class="quote-empty">Tu lista está vacía.<br>Agrega productos desde el <a href="catalogo.html">catálogo</a>.</div>`;

    if (totalEl) totalEl.textContent = "$0";
    if (countEl) countEl.textContent = "0 artículos";

    return;
  }

  cont.innerHTML = carrito.map((i, idx) => `
    <div class="linea-cot">
      <div class="info">
        <b>${i.nombre}</b>
        <span>${i.marca}</span>
      </div>

      <div class="cantidad">
        <button data-menos="${idx}" aria-label="Quitar una pieza">−</button>
        <b>${i.cantidad}</b>
        <button data-mas="${idx}" aria-label="Agregar una pieza">+</button>
      </div>

      <div class="subtotal">${precio(i.precio * i.cantidad)}</div>

      <button class="quitar" data-quitar="${idx}" aria-label="Quitar producto">×</button>
    </div>
  `).join("");

  if (totalEl) {
    totalEl.textContent = precio(totalCarrito());
  }

  if (countEl) {
    const n = carrito.reduce((s, i) => s + i.cantidad, 0);
    countEl.textContent = n + (n === 1 ? " artículo" : " artículos");
  }
}

function actualizarContador() {
  const n = carrito.reduce((s, i) => s + i.cantidad, 0);

  document.querySelectorAll(".contador-carrito").forEach(el => {
    el.textContent = n;
    el.classList.toggle("visible", n > 0);
  });
}

function initCarritoEventos() {
  const cont = document.getElementById("lineasCotizacion");

  if (!cont) return;

  cont.addEventListener("click", e => {
    const menos = e.target.closest("[data-menos]");
    const mas = e.target.closest("[data-mas]");
    const quitar = e.target.closest("[data-quitar]");

    if (menos || mas || quitar) {
      e.preventDefault();
    }

    if (menos) cambiarCantidad(Number(menos.dataset.menos), -1);
    if (mas) cambiarCantidad(Number(mas.dataset.mas), 1);
    if (quitar) quitarItem(Number(quitar.dataset.quitar));
  });
}

/* ---------- Render de productos ---------- */
function renderProductos(lista, contenedorId) {
  const grid = document.getElementById(contenedorId);

  if (!grid) return;

  if (lista.length === 0) {
    grid.innerHTML = `<div class="empty-state"><b>Sin resultados</b>Prueba con otra categoría o término de búsqueda.</div>`;
    return;
  }

  grid.innerHTML = lista.map(p => `
    <article class="product reveal" data-id="${p.id}">
      <div class="product-media">

        ${p.destacado ? '<span class="product-flag">Destacado</span>' : ""}

        <span class="product-ref">
          REF. ${String(p.id).padStart(3, "0")}
        </span>

        <span class="product-draw">
          ${ICONOS[p.icono] || ICONOS.llaves}
        </span>
      </div>

      <div class="product-info">
        <span class="product-brand">${p.marca} · ${p.cat}</span>

        <h3>${p.nombre}</h3>

        <div class="product-foot">
          <span class="product-price">
            ${precio(p.precio)}<small>MXN</small>
          </span>

          <button class="add-btn" data-agregar="${p.id}">
            <b>+</b> Agregar
          </button>
        </div>
      </div>
    </article>
  `).join("");

  observarReveals(grid);
}

function initAgregarEventos() {
  document.addEventListener("click", e => {
    const btn = e.target.closest("[data-agregar]");

    if (!btn) return;

    const p = PRODUCTOS.find(
      x => x.id === Number(btn.dataset.agregar)
    );

    if (!p) return;

    agregarAlCarrito(p.precio, p.nombre, p.marca);

    const original = btn.innerHTML;

    btn.innerHTML = "<b>✓</b> Agregado";
    btn.disabled = true;

    setTimeout(() => {
      btn.innerHTML = original;
      btn.disabled = false;
    }, 1400);
  });
}

/* ---------- Render de catálogos ---------- */
function renderCatalogos() {
  const grid = document.getElementById("gridCatalogos");

  if (!grid) return;

  const limite = Number(grid.dataset.limite) || CATALOGOS.length;

  grid.innerHTML = CATALOGOS.slice(0, limite).map(c => `
    <article class="catalog-card reveal">

      <a class="catalog-cover"
         href="${c.pdf}"
         target="_blank"
         rel="noopener"
         aria-label="Ver catálogo ${c.marca}">

        <img src="assets/catalogos/${c.slug}.jpg"
             alt="Portada del catálogo ${c.marca}"
             loading="lazy" />

        <span class="catalog-overlay">Ver PDF</span>
      </a>

      <div class="catalog-info">
        <div>
          <h3>${c.titulo}</h3>
          <span>${c.marca}</span>
        </div>

        <span class="catalog-arrow">↗</span>
      </div>

    </article>
  `).join("");

  observarReveals(grid);
}

/* ---------- Render de marcas ---------- */
function renderMarcas() {
  const grid = document.getElementById("gridMarcas");

  if (!grid) return;

  grid.innerHTML = MARCAS.map(m => `
    <article class="brand-card reveal">

      <span class="brand-letter" aria-hidden="true">
        ${m.nombre.charAt(0)}
      </span>

      <h3>${m.nombre}</h3>
      <p>${m.desc}</p>

      <a href="catalogos.html">Ver catálogo</a>

    </article>
  `).join("");

  observarReveals(grid);
}

/* ---------- Header ---------- */
function initHeader() {
  const header = document.querySelector(".header");
  const menu = document.getElementById("menuMovil");
  const nav = document.getElementById("nav");
  const btnBuscar = document.getElementById("btnBuscar");
  const panel = document.getElementById("searchPanel");
  const cerrar = document.getElementById("cerrarBuscar");

  if (header) {
    const onScroll = () =>
      header.classList.toggle("scrolled", window.scrollY > 20);

    onScroll();

    window.addEventListener("scroll", onScroll, {
      passive: true
    });
  }

  if (menu && nav) {
    menu.addEventListener("click", () => {
      const abierto = nav.classList.toggle("open");

      menu.classList.toggle("open", abierto);

      menu.setAttribute(
        "aria-expanded",
        abierto ? "true" : "false"
      );

      if (abierto && panel) {
        panel.classList.remove("open");
      }
    });

    nav.querySelectorAll("a").forEach(a => {
      a.addEventListener("click", () => {
        nav.classList.remove("open");
        menu.classList.remove("open");
        menu.setAttribute("aria-expanded", "false");
      });
    });
  }

  if (btnBuscar && panel) {
    btnBuscar.addEventListener("click", () => {
      const abierto = panel.classList.toggle("open");

      if (abierto) {
        if (nav) nav.classList.remove("open");
        if (menu) menu.classList.remove("open");

        setTimeout(() => {
          panel.querySelector("input")?.focus();
        }, 120);
      }
    });

    cerrar?.addEventListener("click", () => {
      panel.classList.remove("open");
    });

    document.addEventListener("keydown", e => {
      if (e.key === "Escape") {
        panel.classList.remove("open");
      }
    });
  }

  const anio = document.getElementById("year");

  if (anio) {
    anio.textContent = new Date().getFullYear();
  }
}

/* ---------- Filtros y búsqueda ---------- */
function initCatalogo() {
  const barra = document.getElementById("filtros");
  const grid = document.getElementById("gridProductos");

  if (!grid || !barra) return;

  const params = new URLSearchParams(window.location.search);

  let categoria = params.get("cat") || "todos";
  let consulta = (params.get("q") || "").trim().toLowerCase();
  let orden = "relevancia";

  const select = document.getElementById("orden");
  const results = document.getElementById("resultados");
  const inputBusqueda = document.getElementById("busquedaCatalogo");

  if (inputBusqueda) {
    inputBusqueda.value = params.get("q") || "";
  }

  barra.querySelectorAll(".filter").forEach(b => {
    b.classList.toggle("activo", b.dataset.cat === categoria);
  });

  barra.addEventListener("click", e => {
    const btn = e.target.closest(".filter");

    if (!btn) return;

    categoria = btn.dataset.cat;

    barra.querySelectorAll(".filter").forEach(b => {
      b.classList.remove("activo");
    });

    btn.classList.add("activo");

    aplicar();
  });

  function aplicar() {
    let lista = PRODUCTOS.slice();

    if (categoria !== "todos") {
      lista = lista.filter(p => p.cat === categoria);
    }

    if (consulta) {
      lista = lista.filter(p =>
        `${p.nombre} ${p.marca} ${p.cat}`
          .toLowerCase()
          .includes(consulta)
      );
    }

    if (orden === "precio-asc") {
      lista.sort((a, b) => a.precio - b.precio);
    }

    if (orden === "precio-desc") {
      lista.sort((a, b) => b.precio - a.precio);
    }

    if (orden === "nombre") {
      lista.sort((a, b) => a.nombre.localeCompare(b.nombre, "es"));
    }

    if (results) {
      results.textContent =
        `${lista.length} ${lista.length === 1 ? "producto" : "productos"}`;
    }

    renderProductos(lista, "gridProductos");
  }

  select?.addEventListener("change", () => {
    orden = select.value;
    aplicar();
  });

  inputBusqueda?.addEventListener("input", () => {
    consulta = inputBusqueda.value.trim().toLowerCase();
    aplicar();
  });

  grid.dataset.iniciado = "1";

  aplicar();
}

/* ---------- Notificaciones ---------- */
function toast(mensaje) {
  let el = document.querySelector(".toast");

  if (!el) {
    el = document.createElement("div");
    el.className = "toast";
    document.body.appendChild(el);
  }

  el.textContent = mensaje;
  el.classList.add("visible");

  clearTimeout(window.__toastTimer);

  window.__toastTimer = setTimeout(() => {
    el.classList.remove("visible");
  }, 3800);
}

/* ---------- Formularios ---------- */
function initFormularios() {
  const formCot = document.getElementById("formCotizacion");

  if (formCot) {
    formCot.addEventListener("submit", async e => {
      e.preventDefault();

      if (carrito.length === 0) {
        toast("Agrega al menos un producto a tu cotización.");
        return;
      }

      const campo = id =>
        formCot.querySelector("#" + id)?.value.trim() || "";

      const datos = {
        nombre: campo("nombre"),
        empresa: campo("empresa"),
        correo: campo("email"),
        telefono: campo("telefono"),
        mensaje: [
          campo("mensaje"),
          "Ciudad: " + campo("ciudad"),
          "Entrega: " + campo("entrega")
        ].join("\n"),

        productos: carrito.map(item => ({
          id: PRODUCTOS.find(p =>
            p.nombre === item.nombre &&
            p.marca === item.marca
          )?.id,

          cantidad: Number(item.cantidad)
        }))
      };

      if (datos.productos.some(p =>
        !Number.isInteger(p.id) ||
        !Number.isInteger(p.cantidad) ||
        p.cantidad <= 0
      )) {
        toast("Hay productos inválidos en la cotización.");
        return;
      }

      const boton = formCot.querySelector('[type="submit"]');

      if (boton) {
        boton.disabled = true;
      }

      try {
        const respuesta = await fetch("/api/cotizaciones", {
          method: "POST",

          headers: {
            "Content-Type": "application/json"
          },

          body: JSON.stringify(datos)
        });

        const resultado = await respuesta.json();

        if (!respuesta.ok) {
          throw new Error(
            resultado.error || "No se pudo registrar la cotización."
          );
        }

        toast("Cotización registrada. Folio: " + resultado.folio);

        console.log("Cotización registrada:", resultado);

        carrito = [];

        guardarCarrito();
        renderCarrito();
        actualizarContador();

        formCot.reset();

      } catch (error) {
        console.error("Error de cotización:", error);
        toast("Error: " + error.message);

      } finally {
        if (boton) {
          boton.disabled = false;
        }
      }
    });
  }

  const formContacto = document.getElementById("formContacto");

  if (formContacto) {
    formContacto.addEventListener("submit", e => {
      e.preventDefault();

      toast("El servicio de contacto aún no está habilitado.");
    });
  }
}

/* ---------- Reveal al hacer scroll ---------- */
let observador = null;

function observarReveals(scope) {
  if (!("IntersectionObserver" in window)) {
    (scope || document)
      .querySelectorAll(".reveal")
      .forEach(el => el.classList.add("in"));

    return;
  }

  if (!observador) {
    observador = new IntersectionObserver(entradas => {
      entradas.forEach(en => {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          observador.unobserve(en.target);
        }
      });
    }, {
      threshold: 0.08,
      rootMargin: "0px 0px -40px 0px"
    });
  }

  (scope || document)
    .querySelectorAll(".reveal:not(.in)")
    .forEach(el => observador.observe(el));
}

/* ---------- Arranque ---------- */
document.addEventListener("DOMContentLoaded", async () => {

  try {
    const respuesta = await fetch("/api/productos");

    if (!respuesta.ok) {
      throw new Error("Error al consultar productos");
    }

    const productosDB = await respuesta.json();

    if (!Array.isArray(productosDB)) {
      throw new Error("Respuesta de productos inválida");
    }

    PRODUCTOS.splice(
      0,
      PRODUCTOS.length,
      ...productosDB
    );

    console.log(
      "Productos cargados desde SQLite:",
      PRODUCTOS.length
    );

  } catch (error) {
    console.error("Error de conexión:", error);

    alert("No se pudo conectar con la base de datos.");

    return;
  }

  initHeader();
  initAgregarEventos();
  initCarritoEventos();
  initFormularios();
  initCatalogo();

  const grid = document.getElementById("gridProductos");

  if (grid && !grid.dataset.iniciado) {
    const soloDestacados = grid.dataset.destacados === "1";

    if (soloDestacados) {
      renderProductos(
        PRODUCTOS.filter(p => p.destacado),
        "gridProductos"
      );
    }
  }

  renderCatalogos();
  renderMarcas();
  renderCarrito();
  actualizarContador();
  observarReveals(document);
});
