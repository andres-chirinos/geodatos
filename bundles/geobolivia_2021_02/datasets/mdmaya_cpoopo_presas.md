---
type: "Dataset"
title: "Cuenca Lago Poopó - Presas, Bolivia"
description: "muestra la georreferenciación e información relevante de las 10 presas ubicadas en el área de intervención de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CPoopo_presas"
    title: "Ítem archivado en Archive.org (mdmaya.CPoopo_presas)"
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
      es: "Cuenca Lago Poopó - Presas, Bolivia"
    alt_label:
      - "mdmaya:CPoopo_presas"
      - "mdmaya.CPoopo_presas"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CPoopo_presas/mdmaya:CPoopo_presas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5541
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Lago Poopó - Presas, Bolivia

muestra la georreferenciación e información relevante de las 10 presas ubicadas en el área de intervención de la Cuenca del Lago Poopó. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `mdmaya:CPoopo_presas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CPoopo_presas`](https://archive.org/details/mdmaya.CPoopo_presas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CPoopo_presas) (`https://archive.org/details/mdmaya.CPoopo_presas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
