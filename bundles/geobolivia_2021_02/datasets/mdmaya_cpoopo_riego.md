---
type: "Dataset"
title: "Cuenca Lago Poopó - Hidrología Sistemas de Riego, Bolivia"
description: "Muestra la ubicación del Sistema de Riego en la Cuenca, corresponde a 119 proyectos relacionados a construcción, mejoramiento y ampliación de sistemas de microriego y riego. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CPoopo_riego"
    title: "Ítem archivado en Archive.org (mdmaya.CPoopo_riego)"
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
      es: "Cuenca Lago Poopó - Hidrología Sistemas de Riego, Bolivia"
    alt_label:
      - "mdmaya:CPoopo_riego"
      - "mdmaya.CPoopo_riego"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CPoopo_riego/mdmaya:CPoopo_riego.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71960
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Lago Poopó - Hidrología Sistemas de Riego, Bolivia

Muestra la ubicación del Sistema de Riego en la Cuenca, corresponde a 119 proyectos relacionados a construcción, mejoramiento y ampliación de sistemas de microriego y riego. Dato del Viceministerio de Recursos Hídricos y Riego a octubre 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CPoopo_riego`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CPoopo_riego`](https://archive.org/details/mdmaya.CPoopo_riego)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CPoopo_riego) (`https://archive.org/details/mdmaya.CPoopo_riego`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
