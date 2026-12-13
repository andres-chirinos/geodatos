---
type: "Dataset"
title: "Cuadriculas Mineras 2023"
description: "Relacion Planimetrica Informativa, Autotirad Jurisdiccional Administrativa Minera, Dirección de Catastro y Cuadriculado Minero, 17 de mayo de 2023."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/metadata.json"
    title: "Metadatos de lapaz:cuadriculasmineras2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuadriculas Mineras 2023"
    alt_label:
      - "lapaz:cuadriculasmineras2023"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 94673
      sha256: "94808d1f5ee1406ca3e56c54c93e95213c9f0f7798aff80fea21c5d11f0e0ab6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 261987
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67744
      sha256: "93618473ccf11ebadee19090ab3b2d9e1d6a81eb0267df75acf96abbd35a004e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.27071, -16.590364, -67.599077, -15.486769]
---

# Cuadriculas Mineras 2023

Relacion Planimetrica Informativa, Autotirad Jurisdiccional Administrativa Minera, Dirección de Catastro y Cuadriculado Minero, 17 de mayo de 2023.

## Ficha técnica

- **Capa original:** `lapaz:cuadriculasmineras2023`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-68.27071, -16.590364, -67.599077, -15.486769]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_cuadriculasmineras2023`).
[^metadata]: Metadatos de lapaz:cuadriculasmineras2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_cuadriculasmineras2023/datapackage.json`).
