/**
 * Página de sugerencias de Hiperfoco (Google Apps Script + Google Sheets).
 *
 * 1. Crea una hoja de cálculo en Google Drive. Menú Extensiones > Apps Script.
 * 2. Borra lo que haya y pega este archivo. Cambia CLAVE por una palabra secreta tuya.
 * 3. Implementar > Nueva implementación > tipo «Aplicación web».
 *    Ejecutar como: Yo. Quién tiene acceso: Cualquier usuario. Copia la URL que termina en /exec.
 * 4. En el servidor, en config/hiperfoco-sugerencias.json, pon esa URL en "url_web" y la misma CLAVE en "clave".
 *
 * La URL /exec es también la página pública: muestra las sugerencias, las más nuevas arriba.
 * En la columna «Estado» de la hoja puedes escribir: Nueva, En revisión, Aceptada, Hecha o Rechazada.
 */
const CLAVE = 'CAMBIA_ESTA_CLAVE';
const TITULO = 'Sugerencias de Hiperfoco';

function hoja_() {
  const libro = SpreadsheetApp.getActiveSpreadsheet();
  let h = libro.getSheetByName('Sugerencias');
  if (!h) {
    h = libro.insertSheet('Sugerencias');
    h.appendRow(['Fecha', 'Jugador', 'Sugerencia', 'Estado', 'Dimensión', 'X', 'Y', 'Z']);
    h.setFrozenRows(1);
  }
  return h;
}

// Evita que un texto que empieza con = + - @ se interprete como fórmula en la hoja
function seguro_(t) {
  t = String(t == null ? '' : t).slice(0, 500);
  return /^[=+\-@]/.test(t) ? "'" + t : t;
}

function doPost(e) {
  let d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return ContentService.createTextOutput('json inválido'); }
  if (d.clave !== CLAVE) return ContentService.createTextOutput('clave incorrecta');
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    hoja_().appendRow([new Date(d.fecha || Date.now()), seguro_(d.jugador), seguro_(d.texto), 'Nueva',
      seguro_(d.dimension), d.x === undefined ? '' : d.x, d.y === undefined ? '' : d.y, d.z === undefined ? '' : d.z]);
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput('ok');
}

function esc_(t) {
  return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function doGet() {
  const filas = hoja_().getDataRange().getValues().slice(1).reverse();
  const colores = { 'Nueva': '#8b8bff', 'En revisión': '#f5c542', 'Aceptada': '#4fd18b', 'Hecha': '#36c2e0', 'Rechazada': '#e05d5d' };
  const tarjetas = filas.map(function (f) {
    const fecha = f[0] instanceof Date ? Utilities.formatDate(f[0], 'America/Santiago', 'dd/MM/yyyy HH:mm') : esc_(f[0]);
    const estado = String(f[3] || 'Nueva');
    const color = colores[estado] || '#9a9a9a';
    return '<article><header><img src="https://mc-heads.net/avatar/' + encodeURIComponent(f[1]) + '/32" alt="">' +
      '<b>' + esc_(f[1]) + '</b><span class="fecha">' + fecha + '</span>' +
      '<span class="estado" style="background:' + color + '">' + esc_(estado) + '</span></header>' +
      '<p>' + esc_(String(f[2]).replace(/^'/, '')) + '</p></article>';
  }).join('');
  const html = '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>' + TITULO + '</title><style>' +
    'body{margin:0;background:#15161c;color:#e9e7f2;font-family:system-ui,sans-serif}' +
    'main{max-width:760px;margin:0 auto;padding:28px 16px}' +
    'h1{font-size:28px;margin:0 0 4px}.sub{color:#9a98ad;margin:0 0 22px}' +
    'code{background:#262836;padding:2px 6px;border-radius:4px;color:#ffd36b}' +
    'article{background:#1f2029;border:1px solid #2d2f3d;border-radius:10px;padding:14px 16px;margin-bottom:12px}' +
    'header{display:flex;align-items:center;gap:10px;flex-wrap:wrap}header img{width:32px;height:32px;border-radius:4px;image-rendering:pixelated}' +
    '.fecha{color:#8d8ba0;font-size:13px}.estado{margin-left:auto;color:#111;font-size:12px;font-weight:700;padding:3px 9px;border-radius:99px}' +
    'p{margin:10px 0 0;line-height:1.5;white-space:pre-wrap;word-wrap:break-word}.vacio{color:#8d8ba0}' +
    '</style></head><body><main><h1>' + TITULO + '</h1>' +
    '<p class="sub">Escribe <code>/sugerencia tu idea</code> dentro del servidor y aparecerá aquí. ' + filas.length + ' en total.</p>' +
    (tarjetas || '<p class="vacio">Todavía no hay sugerencias. ¡Sé el primero!</p>') +
    '</main></body></html>';
  return HtmlService.createHtmlOutput(html).setTitle(TITULO).addMetaTag('viewport', 'width=device-width, initial-scale=1');
}
