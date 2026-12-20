# Terrarium — recursos gráficos

El widget lee `manifest.json` (raíz, rama `main`) y carga las imágenes por jsDelivr, fijadas a un commit:
`https://cdn.jsdelivr.net/gh/jjrmanzanera/terrarium-assets@<rev>/<ruta>`

## Carpetas
- `raw/` — originales tal como salen de ChatGPT (cualquier tamaño). El widget no los usa.
- `w/bg/` — fondos listos para el widget.
- `w/sp/` — animales listos (PNG transparente).

## Fondos (`w/bg/<fase>_<etapa>.jpg`)
- Fases: `dia`, `amanecer`, `lluvia`, `atardecer`, `noche`. Etapas: `joven`, `consolidado`, `maduro`.
- Ejemplo: `w/bg/noche_maduro.jpg`.
- Mismo bosque, mismo encuadre y misma cámara en todos.
- Formato: JPEG de 1100 × 500 px (proporción 2,2:1), recorte centrado desde el original 3:2, calidad ~80, **menos de 250 KB** (máximo absoluto 512 KB).

## Animales (`w/sp/<animal>_<dia|noche>_<n>.png`)
- Animales: `rana`, `caracol`, `mariquita` (solo de día). Ejemplo: `w/sp/rana_dia_1.png`.
- PNG con transparencia real, recortado al contorno, de unos 300 px de alto como máximo y **menos de 100 KB**.
- Luz cenital suave desde arriba a la derecha, como los fondos.

## manifest.json
```json
{
  "version": 1,
  "rev": "<sha del commit que contiene los archivos de w/>",
  "aspect": 2.2,
  "bg": { "dia_maduro": "w/bg/dia_maduro.jpg" },
  "sp": { "rana_dia_1": { "f": "w/sp/rana_dia_1.png", "w": 300, "hpx": 220, "h": 12 } },
  "an": {
    "rana": [[0.62, 0.90]],
    "caracol": [[0.10, 0.60, 0.25, 0.57]],
    "mariquita": [[0.40, 0.85]],
    "poza": [0.70, 0.66, 0.12, 0.05],
    "luciernagas": [0.05, 0.30, 0.95, 0.85]
  }
}
```
- `rev`: el commit que contiene los archivos de `w/`. El manifiesto se sube después, en un commit aparte.
- `sp.*`: `w` y `hpx` son el ancho y el alto en píxeles del PNG; `h` es la altura en puntos en el widget mediano.
- `an`: posiciones como fracción del fondo (0–1): puntos de apoyo de las ranas, tramos de los caracoles (x1, y1, x2, y2), flores de las mariquitas, la poza (centro x, centro y, semiancho, semialto) y la zona de las luciérnagas. Las calcula Claude a partir de las imágenes.
- Cada archivo citado tiene que existir: una ruta rota hace que iOS rechace el widget.
