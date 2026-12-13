---
type: "Dataset"
title: "odontophorusballiviani"
description: "Capa vectorial geonode:odontophorusballiviani de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/metadata.json"
    title: "Metadatos de geonode:odontophorusballiviani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "odontophorusballiviani"
    alt_label:
      - "geonode:odontophorusballiviani"
      - "geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 110427
      sha256: "7eb099840ffda83f659eeeeccc5f87509e499a408f8bc03def33176823e2f75a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2806464
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 123952
      sha256: "33228b1f5121ce228f670f697a03a5a8df5c3ddccaaff0af4c6da600ee9e7fbc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.858328, -17.624998, -65.008327, -11.374997]
---

# odontophorusballiviani

Capa vectorial geonode:odontophorusballiviani de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:odontophorusballiviani`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3044
- **Extensión WGS84:** `[-73.858328, -17.624998, -65.008327, -11.374997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_odontophorusballiviani`).
[^metadata]: Metadatos de geonode:odontophorusballiviani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_odontophorusballiviani/datapackage.json`).
