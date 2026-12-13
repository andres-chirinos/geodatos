---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Presas_ Bolivia"
description: "El mapa muestra la localización de las presas que se hallan en la Cuenca Katari y Lago Menor del Titicaca, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovechamiento. Información del Viceministerio de Recursos Hídricos y Riego…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/metadata.json"
    title: "Metadatos de geonode:ckylmt_presas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Presas_ Bolivia"
    alt_label:
      - "geonode:ckylmt_presas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5172
      sha256: "fedb2404d1cd4b5b283384d6fa60e7bade7578513dc5e19a9494110abecb4e46"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3566
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20921
      sha256: "6657024c3fd66df88485701ae7b9d33e373696980d98fb4741588ce9d4048d66"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.3808, -16.3667, -68.1661, -16.1536]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Presas_ Bolivia

El mapa muestra la localización de las presas que se hallan en la Cuenca Katari y Lago Menor del Titicaca, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovechamiento. Información del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_presas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.3808, -16.3667, -68.1661, -16.1536]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_presas`).
[^metadata]: Metadatos de geonode:ckylmt_presas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_presas/datapackage.json`).
