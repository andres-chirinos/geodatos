---
type: "Dataset"
title: "cranioleucaalbiceps"
description: "Capa vectorial geonode:cranioleucaalbiceps de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/metadata.json"
    title: "Metadatos de geonode:cranioleucaalbiceps en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cranioleucaalbiceps"
    alt_label:
      - "geonode:cranioleucaalbiceps"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42660
      sha256: "60082563d56eb5ca50481ed10d2abb80b48d50858afa0a487799a4f90df7eebd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 987388
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61470
      sha256: "1e33ccb51a584d15d8fc67f90f48ec30f7c8c9e62678df41a699debbd99c4e25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.024994, -17.899998, -64.266661, -13.758331]
---

# cranioleucaalbiceps

Capa vectorial geonode:cranioleucaalbiceps de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cranioleucaalbiceps`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1092
- **Extensión WGS84:** `[-70.024994, -17.899998, -64.266661, -13.758331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cranioleucaalbiceps`).
[^metadata]: Metadatos de geonode:cranioleucaalbiceps en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cranioleucaalbiceps/datapackage.json`).
