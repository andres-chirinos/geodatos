---
type: "Dataset"
title: "Red de Alta Tensión DELAPAZ"
description: "Línea de Alta Tensión DELAPAZ"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/metadata.json"
    title: "Metadatos de lapaz:red_altatension_delapaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Alta Tensión DELAPAZ"
    alt_label:
      - "lapaz:red_altatension_delapaz"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38374
      sha256: "23a353ee0cdd6807aa4827dc2ab0c23e4d25ef1818c8856c3c62cb68243f1d36"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99044
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30419
      sha256: "5be85656e30f672d467ccbed14d1815b36879b17c1f4ca83112a589986d7ec25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034611, -16.650663, -68.063118, -15.764972]
---

# Red de Alta Tensión DELAPAZ

Línea de Alta Tensión DELAPAZ

## Ficha técnica

- **Capa original:** `lapaz:red_altatension_delapaz`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-69.034611, -16.650663, -68.063118, -15.764972]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_altatension_delapaz`).
[^metadata]: Metadatos de lapaz:red_altatension_delapaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_altatension_delapaz/datapackage.json`).
