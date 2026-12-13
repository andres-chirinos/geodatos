---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Ríos Bolivia"
description: "El mapa muestra los ríos que conforman la Cuenca Katari y Lago Menor del Titicaca, a escala 1:50.000, información actualizada en base a imágenes satelitales Bing Maps 2016, dato del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/metadata.json"
    title: "Metadatos de geonode:ckylmt_rios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Ríos Bolivia"
    alt_label:
      - "geonode:ckylmt_rios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6187292
      sha256: "d52749d0be8c551764a068a95bf344389b2f4d5fd628cde03cd3a0b001719bf6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13836796
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1290077
      sha256: "5f74f7893cd73fb99c6ea409522b516cddf769f047bbdf013dcf9beca3889f09"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192606, -17.058088, -68.065863, -16.005727]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Ríos Bolivia

El mapa muestra los ríos que conforman la Cuenca Katari y Lago Menor del Titicaca, a escala 1:50.000, información actualizada en base a imágenes satelitales Bing Maps 2016, dato del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_rios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8780
- **Extensión WGS84:** `[-69.192606, -17.058088, -68.065863, -16.005727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_rios`).
[^metadata]: Metadatos de geonode:ckylmt_rios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_rios/datapackage.json`).
