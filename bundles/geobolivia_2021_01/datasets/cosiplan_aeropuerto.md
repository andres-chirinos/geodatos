---
type: "Dataset"
title: "Mapa de Aeropuertos de Suramerica, 2015"
description: "El mapa localiza los aeropuestos que se encuentran en Suramerica, información actualizada a 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.aeropuerto"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.aeropuerto)"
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
      es: "Mapa de Aeropuertos de Suramerica, 2015"
    alt_label:
      - "cosiplan:aeropuerto"
      - "geobolivia_cosiplan.aeropuerto"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.aeropuerto/cosiplan:aeropuerto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 335248
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Aeropuertos de Suramerica, 2015

El mapa localiza los aeropuestos que se encuentran en Suramerica, información actualizada a 2015.

## Ficha técnica

- **Capa original:** `cosiplan:aeropuerto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.aeropuerto`](https://archive.org/details/geobolivia_cosiplan.aeropuerto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.aeropuerto) (`https://archive.org/details/geobolivia_cosiplan.aeropuerto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
