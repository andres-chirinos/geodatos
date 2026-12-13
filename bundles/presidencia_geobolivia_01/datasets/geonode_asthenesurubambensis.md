---
type: "Dataset"
title: "asthenesurubambensis"
description: "Capa vectorial geonode:asthenesurubambensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/metadata.json"
    title: "Metadatos de geonode:asthenesurubambensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "asthenesurubambensis"
    alt_label:
      - "geonode:asthenesurubambensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 119771
      sha256: "91f66be580a3a3844c2028c25313a59f1adf7f0787aa8672062c045e5cebdf82"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2504072
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 118675
      sha256: "c0e966393ff9fd5167c943387854541e73c410c9502151cb84a99537c6d95f8d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.591661, -17.633331, -65.066661, -7.499997]
---

# asthenesurubambensis

Capa vectorial geonode:asthenesurubambensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:asthenesurubambensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4412
- **Extensión WGS84:** `[-77.591661, -17.633331, -65.066661, -7.499997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asthenesurubambensis`).
[^metadata]: Metadatos de geonode:asthenesurubambensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asthenesurubambensis/datapackage.json`).
