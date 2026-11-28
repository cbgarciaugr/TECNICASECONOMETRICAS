# Material de Técnicas Econométricas (HTML para el alumnado)

Genera un único HTML (`docs/index.html`) a partir de los archivos R Markdown de `rmd/`.

## Estructura
- `rmd/` – ficheros: .Rmd, 
- `ayudas.py` – **textos de las ayudas** (glosario, guía de `summary()`, recuadros por sesión/práctica).
- `estilo.css`, `app.js` – diseño y funcionalidad (botón copiar, índice lateral).
- `build.py` – orquesta la conversión. Lista de documentos y orden en `DOCS`.
- `docs/index.html` – resultado (publicable con GitHub Pages: Settings → Pages → carpeta `/docs`).

## Requisitos
- [Pandoc](https://pandoc.org/installing.html) (≥ 3.1)
- Python 3 y `pip install -r requirements.txt`

## Uso
```
python build.py
```
Para añadir o reordenar sesiones, edita la lista `DOCS` de `build.py`. Para añadir ayudas a un documento, usa su clave en el diccionario `AYUDAS` de `ayudas.py` (el texto del encabezado ancla la caja al final de esa sección).

- `data/` – datos de las sesiones y prácticas (`greene8_3.xlsx`, `bd4_consumoelectrico.xlsx`, `data7-2.csv`, `data3-11.txt`, `Wissel.txt`, `data9-1.txt`, `intqrt.txt`). Los alumnos deben tenerlos en su carpeta de trabajo de R.
