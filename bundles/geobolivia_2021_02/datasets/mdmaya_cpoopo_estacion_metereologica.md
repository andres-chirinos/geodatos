---
type: "Dataset"
title: "Cuenca Lago Poopó - Estaciones Meteorológicas, Bolivia"
description: "Muestra la georreferenciación e información relevante de las 72 estaciones meteorológicas ubicadas a dentro y al contorno de la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CPoopo_estacion_metereologica"
    title: "Ítem archivado en Archive.org (mdmaya.CPoopo_estacion_metereologica)"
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
      es: "Cuenca Lago Poopó - Estaciones Meteorológicas, Bolivia"
    alt_label:
      - "mdmaya:CPoopo_estacion_metereologica"
      - "mdmaya.CPoopo_estacion_metereologica"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CPoopo_estacion_metereologica/mdmaya:CPoopo_estacion_metereologica.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32193
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Lago Poopó - Estaciones Meteorológicas, Bolivia

Muestra la georreferenciación e información relevante de las 72 estaciones meteorológicas ubicadas a dentro y al contorno de la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CPoopo_estacion_metereologica`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CPoopo_estacion_metereologica`](https://archive.org/details/mdmaya.CPoopo_estacion_metereologica)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CPoopo_estacion_metereologica) (`https://archive.org/details/mdmaya.CPoopo_estacion_metereologica`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
