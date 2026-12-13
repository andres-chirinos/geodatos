---
type: "Dataset"
title: "Mapa de Control Fronterizo Suramerica, 2015"
description: "Puntos que representan la ubicación geográfica de instalaciones establecidas y reconocidas oficialmente como puestos de control de gobierno donde se regula la entrada y salida de personas y bienes de un país."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.control_fronterizo"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.control_fronterizo)"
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
      es: "Mapa de Control Fronterizo Suramerica, 2015"
    alt_label:
      - "cosiplan:control_fronterizo"
      - "geobolivia_cosiplan.control_fronterizo"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.control_fronterizo/cosiplan:control_fronterizo.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 276270
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Control Fronterizo Suramerica, 2015

Puntos que representan la ubicación geográfica de instalaciones establecidas y reconocidas oficialmente como puestos de control de gobierno donde se regula la entrada y salida de personas y bienes de un país.

## Ficha técnica

- **Capa original:** `cosiplan:control_fronterizo`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.control_fronterizo`](https://archive.org/details/geobolivia_cosiplan.control_fronterizo)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.control_fronterizo) (`https://archive.org/details/geobolivia_cosiplan.control_fronterizo`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
