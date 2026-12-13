---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Lago y Lagunas_ Bolivia"
description: "El mapa muestra el lago y las lagunas del área de intervención de la Cuenca Katari y Lago Menor del Titicaca a escala 1:250.000, información actualizada en base a imágenes satelitales Bing Maps 2016. Información obtenida del Viceministerio de Recursos Hídricos y Riego a agosto del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/metadata.json"
    title: "Metadatos de geonode:ckylmt_lago_lagunas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Lago y Lagunas_ Bolivia"
    alt_label:
      - "geonode:ckylmt_lago_lagunas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 552997
      sha256: "e776a5a60033fed3702266907b96cd06745e9c493bf3132bad70d2d68fb19f3e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1117067
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109288
      sha256: "f1be466844fffe96e872765f3313cbf361f34497c8fdba7f5f40181cfeb095b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034321, -16.933201, -68.100842, -15.226027]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Lago y Lagunas_ Bolivia

El mapa muestra el lago y las lagunas del área de intervención de la Cuenca Katari y Lago Menor del Titicaca a escala 1:250.000, información actualizada en base a imágenes satelitales Bing Maps 2016. Información obtenida del Viceministerio de Recursos Hídricos y Riego a agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_lago_lagunas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 235
- **Extensión WGS84:** `[-70.034321, -16.933201, -68.100842, -15.226027]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_lago_lagunas`).
[^metadata]: Metadatos de geonode:ckylmt_lago_lagunas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_lago_lagunas/datapackage.json`).
