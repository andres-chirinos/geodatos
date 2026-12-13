---
type: "Dataset"
title: "electherodactyluszongoensis"
description: "Capa vectorial geonode:electherodactyluszongoensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/metadata.json"
    title: "Metadatos de geonode:electherodactyluszongoensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "electherodactyluszongoensis"
    alt_label:
      - "geonode:electherodactyluszongoensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3091
      sha256: "5d1fce1cd62c37a9bbf5b0725f8af598185258e7ff3239efa419a7cea353180d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6968
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20481
      sha256: "c5186af7f5079ad3bc268a97bc4c9ab6b7e16ac212d082e7084f7589f6453905"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.183328, -16.199998, -68.049994, -16.066664]
---

# electherodactyluszongoensis

Capa vectorial geonode:electherodactyluszongoensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:electherodactyluszongoensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.183328, -16.199998, -68.049994, -16.066664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_electherodactyluszongoensis`).
[^metadata]: Metadatos de geonode:electherodactyluszongoensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_electherodactyluszongoensis/datapackage.json`).
