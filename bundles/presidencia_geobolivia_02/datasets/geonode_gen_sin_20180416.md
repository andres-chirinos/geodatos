---
type: "Dataset"
title: "Centrales Generadoras al Sistema Interconectado Nacional, Bolivia 2018"
description: "El mapa muestra las centrales generadoras que inyectan al Sistema Interconectado Nacional (SIN) para el 16 de Abril de 2018 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA). Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biom…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/metadata.json"
    title: "Metadatos de geonode:gen_sin_20180416 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales Generadoras al Sistema Interconectado Nacional, Bolivia 2018"
    alt_label:
      - "geonode:gen_sin_20180416"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6445
      sha256: "0cbea494d46d9f647d71da27e34c2c26e135d208efbb0b4b971c9aeaf5782d9e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15408
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25089
      sha256: "1bcb079fa4c6844c855251500c5be10cde1c0b799aeba2fe0ebcc680fdcb583e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.18338, -21.835192, -63.139838, -13.747522]
---

# Centrales Generadoras al Sistema Interconectado Nacional, Bolivia 2018

El mapa muestra las centrales generadoras que inyectan al Sistema Interconectado Nacional (SIN) para el 16 de Abril de 2018 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas (VMEEA). Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar, de acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga CNDC.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20180416`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-68.18338, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20180416`).
[^metadata]: Metadatos de geonode:gen_sin_20180416 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20180416/datapackage.json`).
