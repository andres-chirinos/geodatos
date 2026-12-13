---
type: "Dataset"
title: "bufoquechua"
description: "Capa vectorial geonode:bufoquechua de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/metadata.json"
    title: "Metadatos de geonode:bufoquechua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bufoquechua"
    alt_label:
      - "geonode:bufoquechua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11818
      sha256: "312e4a2894c42b97f8cac9f049f3999b09b442b68f528bb9b2e37c15cb060022"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 197422
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33676
      sha256: "cd45a10d579bfc86543e2cc532aeacc1daebef8106475cdca92ebc1b20d1430f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.291661, -17.808331, -64.466661, -16.541664]
---

# bufoquechua

Capa vectorial geonode:bufoquechua de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:bufoquechua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 252
- **Extensión WGS84:** `[-66.291661, -17.808331, -64.466661, -16.541664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bufoquechua`).
[^metadata]: Metadatos de geonode:bufoquechua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bufoquechua/datapackage.json`).
