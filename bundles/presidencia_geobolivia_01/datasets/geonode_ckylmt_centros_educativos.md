---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Unidades Educativas_ Bolivia"
description: "El mapa muestra las 953 unidades educativas que se localizan en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/metadata.json"
    title: "Metadatos de geonode:ckylmt_centros_educativos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Unidades Educativas_ Bolivia"
    alt_label:
      - "geonode:ckylmt_centros_educativos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57355
      sha256: "3289c03a1fbce1c279a4e74cca539a22ebbcc5fa642372757b5ff1de21f64f25"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 327077
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41571
      sha256: "b53ef671956e12ec76eddeacf3f2a779f1c777169b4372fa66dd5bb3fe3cb5c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.203161, -17.004147, -68.086586, -15.987982]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - Unidades Educativas_ Bolivia

El mapa muestra las 953 unidades educativas que se localizan en el área de intervención de la Cuenca Katari y Lago Menor del Titicaca. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_centros_educativos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 953
- **Extensión WGS84:** `[-69.203161, -17.004147, -68.086586, -15.987982]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ckylmt_centros_educativos`).
[^metadata]: Metadatos de geonode:ckylmt_centros_educativos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ckylmt_centros_educativos/datapackage.json`).
