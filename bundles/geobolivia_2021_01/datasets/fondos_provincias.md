---
type: "Dataset"
title: "Limites provinciales"
description: "Limite referencial de provincias"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fondos.provincias"
    title: "Ítem archivado en Archive.org (geobolivia_fondos.provincias)"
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
      es: "Limites provinciales"
    alt_label:
      - "fondos:provincias"
      - "geobolivia_fondos.provincias"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fondos.provincias/fondos:provincias.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17618379
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Limites provinciales

Limite referencial de provincias

## Ficha técnica

- **Capa original:** `fondos:provincias`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fondos.provincias`](https://archive.org/details/geobolivia_fondos.provincias)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fondos.provincias) (`https://archive.org/details/geobolivia_fondos.provincias`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
