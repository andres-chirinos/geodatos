---
type: "Dataset"
title: "Aerodromos 2013"
description: "Pistas y aeropuertos administrados por AASANA en territorio nacional"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/aasana.aerodromos"
    title: "Ítem archivado en Archive.org (aasana.aerodromos)"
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
      es: "Aerodromos 2013"
    alt_label:
      - "aasana:aerodromos"
      - "aasana.aerodromos"
  distributions:
    - ref: "https://archive.org/download/aasana.aerodromos/aasana:aerodromos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15743
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Aerodromos 2013

Pistas y aeropuertos administrados por AASANA en territorio nacional

## Ficha técnica

- **Capa original:** `aasana:aerodromos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`aasana.aerodromos`](https://archive.org/details/aasana.aerodromos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (aasana.aerodromos) (`https://archive.org/details/aasana.aerodromos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
