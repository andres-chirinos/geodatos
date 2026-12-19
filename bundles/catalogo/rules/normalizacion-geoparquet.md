---
type: "Rule"
title: "Regla de Normalización a GeoParquet"
description: "Requisitos para convertir capas archivadas a GeoParquet en EPSG:4326 con columna bbox y perfil Data Package."
tags:
  - "rule"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "codigo-regla"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/normalizar.py"
    title: "Pipeline de normalización (archivar/normalizar.py)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-19T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/concepts/geoparquet-bolivia.md"
    - predicate: "skos:related"
      path: "/classifications/motivos_omision_normalizacion.md"
---

# Regla de Normalización a GeoParquet

Toda capa elegible se reproyecta a `EPSG:4326`, añade columna estructural `bbox`, genera su perfil determinista `datapackage.json` y colección STAC `collection.json`, y actualiza `archivar/paquetes.csv` marcando `normalizado=True`. Las omisiones se registran con causa tipificada en `archivar/normalizar_omitidos.csv`.[^codigo-regla]

[^codigo-regla]: Pipeline de normalización (archivar/normalizar.py) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/normalizar.py`).
