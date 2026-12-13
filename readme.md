Una lista actualizada de datos geográficos sobre Bolivia.

Estructura del repositorio:

- `descubrir/`: índice vivo de capas y monitoreo de fuentes geoserver.
- `evaluar/`: estimación, priorización y preparación de datasets candidatos a archivado.
- `archivar/`: preservación de datasets vectoriales y mantenimiento del índice archivado.
- `bundles/`: catálogo federado en formato [ODKN v0.4 / OKF v0.3](https://github.com/andres-chirinos/odkn) con bundles hermanos por fuente y hub central (`bundles/catalogo/`).
- `publicar/`: sitio estático y vistas públicas del índice vivo y del archivo.

Catálogo ODKN:

```bash
python -m archivar.catalogo_odkn build
python -m archivar.catalogo_odkn validate
python -m archivar.catalogo_odkn pack --out dist/odkn
```

[Explorar](https://mauforonda.github.io/geodatos/)
