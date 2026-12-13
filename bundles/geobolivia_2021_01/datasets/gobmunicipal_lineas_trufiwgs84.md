---
type: "Dataset"
title: "Mapa de las Líneas de Transporte de Trufi del Municipio de La Paz"
description: "muestra información de las lineas de transporte de la modalidad de taxi de ruta fija (Trufi), la cual se extiende por el territorio urbano, para brindar el servicio a diferentes barrios del Municipio de La Paz, dato GAMLP año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.lineas_trufiwgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.lineas_trufiwgs84)"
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
      es: "Mapa de las Líneas de Transporte de Trufi del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:lineas_trufiwgs84"
      - "geobolivia_GobMunicipal.lineas_trufiwgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.lineas_trufiwgs84/GobMunicipal:lineas_trufiwgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1403564
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de las Líneas de Transporte de Trufi del Municipio de La Paz

muestra información de las lineas de transporte de la modalidad de taxi de ruta fija (Trufi), la cual se extiende por el territorio urbano, para brindar el servicio a diferentes barrios del Municipio de La Paz, dato GAMLP año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:lineas_trufiwgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.lineas_trufiwgs84`](https://archive.org/details/geobolivia_GobMunicipal.lineas_trufiwgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.lineas_trufiwgs84) (`https://archive.org/details/geobolivia_GobMunicipal.lineas_trufiwgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
