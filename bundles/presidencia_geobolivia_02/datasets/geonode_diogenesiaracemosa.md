---
type: "Dataset"
title: "diogenesiaracemosa"
description: "Capa vectorial geonode:diogenesiaracemosa de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/metadata.json"
    title: "Metadatos de geonode:diogenesiaracemosa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "diogenesiaracemosa"
    alt_label:
      - "geonode:diogenesiaracemosa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19684
      sha256: "787d56dd580d60ec95487b9396dff20f6f112ea700583f8e2ccd0cca388d024a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 467130
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48445
      sha256: "213a10c1739a899a0df6509604287eba2c8680c5452eec0984bd7c6c317b1387"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.491661, -17.674998, -64.691661, -16.424998]
---

# diogenesiaracemosa

Capa vectorial geonode:diogenesiaracemosa de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:diogenesiaracemosa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 536
- **Extensión WGS84:** `[-66.491661, -17.674998, -64.691661, -16.424998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_diogenesiaracemosa`).
[^metadata]: Metadatos de geonode:diogenesiaracemosa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_diogenesiaracemosa/datapackage.json`).
