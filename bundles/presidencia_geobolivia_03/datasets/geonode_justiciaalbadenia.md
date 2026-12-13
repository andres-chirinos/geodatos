---
type: "Dataset"
title: "justiciaalbadenia"
description: "Capa vectorial geonode:justiciaalbadenia de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/metadata.json"
    title: "Metadatos de geonode:justiciaalbadenia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciaalbadenia"
    alt_label:
      - "geonode:justiciaalbadenia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50044
      sha256: "3a5b685246243296ac9dd7a1d8886e716c4b1902b65d0c0b2bbac9e5e594582f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1364852
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88434
      sha256: "731d68b0ce51e073affa827c030a1e59a7b85fce321411ef6d1720a98e0ee77e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.358328, -16.708331, -66.083327, -13.174998]
---

# justiciaalbadenia

Capa vectorial geonode:justiciaalbadenia de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciaalbadenia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1212
- **Extensión WGS84:** `[-69.358328, -16.708331, -66.083327, -13.174998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaalbadenia`).
[^metadata]: Metadatos de geonode:justiciaalbadenia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaalbadenia/datapackage.json`).
