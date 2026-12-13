---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Isoyetas_ Bolivia"
description: "El mapa muestra la distribución espacial de isoyetas, que representan la misma precipitación en la Cuenca del Río Mizque los rangos van de 28 a 71 mm, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/metadata.json"
    title: "Metadatos de geonode:criomizque_isoyeta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Isoyetas_ Bolivia"
    alt_label:
      - "geonode:criomizque_isoyeta"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12621818
      sha256: "d3f49f310ff2fbf9791baafe96bec5888ee2b4ac2f37fed616f27bc2e02d70f0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25029090
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 913196
      sha256: "35e820a421807452b137692d45f1c6013fe4d90e33e596f6a074b6e19581f754"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.787854, -18.715702, -64.112993, -17.49917]
---

# Plan Director Cuenca Río Mizque - Isoyetas_ Bolivia

El mapa muestra la distribución espacial de isoyetas, que representan la misma precipitación en la Cuenca del Río Mizque los rangos van de 28 a 71 mm, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_isoyeta`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-65.787854, -18.715702, -64.112993, -17.49917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_isoyeta`).
[^metadata]: Metadatos de geonode:criomizque_isoyeta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_isoyeta/datapackage.json`).
