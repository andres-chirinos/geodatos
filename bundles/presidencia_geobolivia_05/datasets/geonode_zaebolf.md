---
type: "Dataset"
title: "Mapa de zonificación agroecológica de Bolivia, 2002"
description: "La zonificación agroecológica y socioeconómica (ZAE) representa zonas de uso sostenible de la tierra y sus recursos naturales renovables. La zonficiación busca ordenar el uso del mismo de acuerdo a su aptitud considerando las condiciones socioeconómicas bajo las cuales opera la población usuaria de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zaebolf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zaebolf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/metadata.json"
    title: "Metadatos de geonode:zaebolf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonificación agroecológica de Bolivia, 2002"
    alt_label:
      - "geonode:zaebolf"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zaebolf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zaebolf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11429153
      sha256: "866970a567d801696ea55a18c1218262ab2bc154e09005a6f935e189c3f3ac77"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zaebolf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25407991
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zaebolf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3992868
      sha256: "989f8fd05b1362ceb46f25ce167dc0674543a05fcaccaba36ef22100054633a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640522, -22.908049, -57.452178, -9.654648]
---

# Mapa de zonificación agroecológica de Bolivia, 2002

La zonificación agroecológica y socioeconómica (ZAE) representa zonas de uso sostenible de la tierra y sus recursos naturales renovables. La zonficiación busca  ordenar el uso del mismo de acuerdo a su aptitud considerando las condiciones socioeconómicas bajo las cuales opera la población usuaria de la tierra. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:zaebolf`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zaebolf`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zaebolf)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.640522, -22.908049, -57.452178, -9.654648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zaebolf) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zaebolf`).
[^metadata]: Metadatos de geonode:zaebolf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zaebolf/datapackage.json`).
