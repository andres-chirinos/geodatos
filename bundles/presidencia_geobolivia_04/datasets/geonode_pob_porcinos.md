---
type: "Dataset"
title: "pob_porcinos"
description: "Capa vectorial geonode:pob_porcinos de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/metadata.json"
    title: "Metadatos de geonode:pob_porcinos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pob_porcinos"
    alt_label:
      - "geonode:pob_porcinos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7209517
      sha256: "09bcc3628c711c82bc32c41b61cf04527938871d95a8159ce58f0b686048d7e4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22444376
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1862326
      sha256: "56a75d4e68edf9e4f52347fb944a2d4a8a77b0a551b04c80794e7d00fc3e9ee9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.454849, -9.669644]
---

# pob_porcinos

Capa vectorial geonode:pob_porcinos de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pob_porcinos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 303
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.454849, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_porcinos`).
[^metadata]: Metadatos de geonode:pob_porcinos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_porcinos/datapackage.json`).
