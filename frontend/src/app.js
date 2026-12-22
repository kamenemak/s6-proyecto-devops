const estado = document.getElementById("estado");
const filas = document.getElementById("filas");
const selector = document.getElementById("categoria");
let documentos = [];

function pintar() {
  filas.replaceChildren();
  documentos
    .filter((d) => !selector.value || d.categoria === selector.value)
    .forEach((d) => {
      const fila = filas.insertRow();
      [d.titulo, d.categoria, d.version].forEach((v) => (fila.insertCell().textContent = v));
    });
}

async function pedir(ruta) {
  const respuesta = await fetch(ruta);
  if (!respuesta.ok) throw new Error(respuesta.status);
  return respuesta.json();
}

async function iniciar() {
  try {
    const salud = await pedir("/health");
    estado.textContent = `Servicio disponible (entorno ${salud.entorno}, versión ${salud.version})`;
    estado.className = "estado ok";
    documentos = (await pedir("/api/documentos")).documentos;
    new Set(documentos.map((d) => d.categoria)).forEach((c) => selector.add(new Option(c)));
    pintar();
  } catch (error) {
    estado.textContent = "Servicio no disponible";
    estado.className = "estado error";
  }
}

selector.addEventListener("change", pintar);
iniciar();
