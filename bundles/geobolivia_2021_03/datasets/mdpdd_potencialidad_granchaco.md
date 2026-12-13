---
type: "Dataset"
title: "Mapa de Potencialidades de la Region del Chaco"
description: "Información geográfica de la mancomunidad de municipios de la región del chaco boliviano"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.potencialidad_granchaco"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.potencialidad_granchaco)"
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
      es: "Mapa de Potencialidades de la Region del Chaco"
    alt_label:
      - "mdpdd:potencialidad_granchaco"
      - "geobolivia_mdpdd.potencialidad_granchaco"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.potencialidad_granchaco/mdpdd:potencialidad_granchaco.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1922151
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Potencialidades de la Region del Chaco

Información geográfica de la mancomunidad de municipios de la región del chaco boliviano

## Ficha técnica

- **Capa original:** `mdpdd:potencialidad_granchaco`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.potencialidad_granchaco`](https://archive.org/details/geobolivia_mdpdd.potencialidad_granchaco)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.potencialidad_granchaco) (`https://archive.org/details/geobolivia_mdpdd.potencialidad_granchaco`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
