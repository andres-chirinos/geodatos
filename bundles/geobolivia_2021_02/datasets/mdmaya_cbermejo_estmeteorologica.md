---
type: "Dataset"
title: "Estaciones Meteorológicas - Cuenca Río Bermejo, Bolivia"
description: "Muestra las 82 estaciones meteorológicas de la Cuenca del Río Bermejo que se halla en el departamento de Tarija, datos del SENAMHI. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CBermejo_EstMeteorologica"
    title: "Ítem archivado en Archive.org (mdmaya.CBermejo_EstMeteorologica)"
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
      es: "Estaciones Meteorológicas - Cuenca Río Bermejo, Bolivia"
    alt_label:
      - "mdmaya:CBermejo_EstMeteorologica"
      - "mdmaya.CBermejo_EstMeteorologica"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CBermejo_EstMeteorologica/mdmaya:CBermejo_EstMeteorologica.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33074
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Estaciones Meteorológicas - Cuenca Río Bermejo, Bolivia

Muestra las 82 estaciones meteorológicas de la Cuenca del Río Bermejo que se halla en el departamento de Tarija, datos del  SENAMHI. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CBermejo_EstMeteorologica`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CBermejo_EstMeteorologica`](https://archive.org/details/mdmaya.CBermejo_EstMeteorologica)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CBermejo_EstMeteorologica) (`https://archive.org/details/mdmaya.CBermejo_EstMeteorologica`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
