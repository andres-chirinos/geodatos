---
type: "Dataset"
title: "Presas - Cuenca Río Bermejo, Bolivia"
description: "Muestra la localización de las 5 presas en la Cuenca del Río Bermejo ubicado en el departamento de Tarija a escala 1:250.000, los usos son: Ambiental, Conservación y principal para Riego. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CBermejo_Presa"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CBermejo_Presa)"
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
      es: "Presas - Cuenca Río Bermejo, Bolivia"
    alt_label:
      - "mdmaya:CBermejo_Presa"
      - "geobolivia_mdmaya.CBermejo_Presa"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CBermejo_Presa/mdmaya:CBermejo_Presa.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2819
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Presas - Cuenca Río Bermejo, Bolivia

Muestra la localización de las 5 presas en la Cuenca del Río Bermejo ubicado en el departamento de Tarija a escala 1:250.000, los usos son: Ambiental, Conservación y principal para Riego. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CBermejo_Presa`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CBermejo_Presa`](https://archive.org/details/geobolivia_mdmaya.CBermejo_Presa)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CBermejo_Presa) (`https://archive.org/details/geobolivia_mdmaya.CBermejo_Presa`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
