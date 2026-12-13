---
type: "Dataset"
title: "Cuenca Lago Poopó - Geología Estructural, Bolivia"
description: "Muestra las estructuras geológicas en la Cuenca del Lago Poopó: Fallas, Anticlinales y Sinclinales, dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CPoopo_geologia_estructural"
    title: "Ítem archivado en Archive.org (mdmaya.CPoopo_geologia_estructural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca Lago Poopó - Geología Estructural, Bolivia"
    alt_label:
      - "mdmaya:CPoopo_geologia_estructural"
      - "mdmaya.CPoopo_geologia_estructural"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CPoopo_geologia_estructural/mdmaya:CPoopo_geologia_estructural.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 458526
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Lago Poopó - Geología Estructural, Bolivia

Muestra las estructuras geológicas en la Cuenca del Lago Poopó: Fallas, Anticlinales y Sinclinales, dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CPoopo_geologia_estructural`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CPoopo_geologia_estructural`](https://archive.org/details/mdmaya.CPoopo_geologia_estructural)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CPoopo_geologia_estructural) (`https://archive.org/details/mdmaya.CPoopo_geologia_estructural`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
