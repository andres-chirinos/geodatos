---
type: "Dataset"
title: "aphelandrarusbyi"
description: "Capa vectorial geonode:aphelandrarusbyi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/metadata.json"
    title: "Metadatos de geonode:aphelandrarusbyi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aphelandrarusbyi"
    alt_label:
      - "geonode:aphelandrarusbyi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 104651
      sha256: "35f193af24ce640d17ca9ffaaa18bc109df59cdfebd6cf8814528b7f86753e03"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2801952
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 140990
      sha256: "b15c065706d43ff1fcd1d6d50fee2e42f9364c7658614f508a809c7be3a3ee31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.041661, -19.141665, -61.916661, -14.166664]
---

# aphelandrarusbyi

Capa vectorial geonode:aphelandrarusbyi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:aphelandrarusbyi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2860
- **Extensión WGS84:** `[-68.041661, -19.141665, -61.916661, -14.166664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandrarusbyi`).
[^metadata]: Metadatos de geonode:aphelandrarusbyi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandrarusbyi/datapackage.json`).
