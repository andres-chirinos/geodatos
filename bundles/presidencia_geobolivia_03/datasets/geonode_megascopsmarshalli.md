---
type: "Dataset"
title: "megascopsmarshalli"
description: "Capa vectorial geonode:megascopsmarshalli de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/metadata.json"
    title: "Metadatos de geonode:megascopsmarshalli en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "megascopsmarshalli"
    alt_label:
      - "geonode:megascopsmarshalli"
      - "geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30218
      sha256: "6bd3efc99d385ff74e42123ec3a3b07519ac265192cc700d0ebeb405f76a0a62"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 681962
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46047
      sha256: "1e46b5878990120bbb1ed4c0e53599e962aa63fdb04f574b0ce5fa30dcd77639"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.841661, -17.366664, -65.374994, -10.074997]
---

# megascopsmarshalli

Capa vectorial geonode:megascopsmarshalli de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:megascopsmarshalli`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 644
- **Extensión WGS84:** `[-75.841661, -17.366664, -65.374994, -10.074997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_megascopsmarshalli`).
[^metadata]: Metadatos de geonode:megascopsmarshalli en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_megascopsmarshalli/datapackage.json`).
