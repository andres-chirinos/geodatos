---
type: "Dataset"
title: "Aeropuertos AASANA, Bolivia 2018"
description: "localización de los principales aeropuertos internacionales y nacionales que están en el territorio nacional, los mismos ocupan una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizada de la Administración de Aeropuertos y Servicios…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/aasana.aeropuertos_2018"
    title: "Ítem archivado en Archive.org (aasana.aeropuertos_2018)"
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
      es: "Aeropuertos AASANA, Bolivia 2018"
    alt_label:
      - "aasana:aeropuertos_2018"
      - "aasana.aeropuertos_2018"
  distributions:
    - ref: "https://archive.org/download/aasana.aeropuertos_2018/aasana:aeropuertos_2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13282
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Aeropuertos AASANA, Bolivia 2018

localización de los principales aeropuertos internacionales y nacionales que están en el territorio nacional, los mismos ocupan una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizada de la Administración de Aeropuertos y Servicios Auxiliares a la Navegación Aérea (AASANA), actualizado a junio 2018.

## Ficha técnica

- **Capa original:** `aasana:aeropuertos_2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`aasana.aeropuertos_2018`](https://archive.org/details/aasana.aeropuertos_2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (aasana.aeropuertos_2018) (`https://archive.org/details/aasana.aeropuertos_2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
