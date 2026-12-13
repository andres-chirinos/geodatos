---
type: "Dataset"
title: "Distritos y macrodistritos"
description: "Distritos y macrodistritos de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Distritos_Macrodistritos"
    title: "Ítem archivado en Archive.org (ird.Distritos_Macrodistritos)"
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
      es: "Distritos y macrodistritos"
    alt_label:
      - "ird:Distritos_Macrodistritos"
      - "ird.Distritos_Macrodistritos"
  distributions:
    - ref: "https://archive.org/download/ird.Distritos_Macrodistritos/ird:Distritos_Macrodistritos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47395
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Distritos y macrodistritos

Distritos y macrodistritos de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Distritos_Macrodistritos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Distritos_Macrodistritos`](https://archive.org/details/ird.Distritos_Macrodistritos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Distritos_Macrodistritos) (`https://archive.org/details/ird.Distritos_Macrodistritos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
