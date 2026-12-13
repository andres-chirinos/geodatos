---
type: "Dataset"
title: "atlapetesrufinucha"
description: "Capa vectorial geonode:atlapetesrufinucha de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/metadata.json"
    title: "Metadatos de geonode:atlapetesrufinucha en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "atlapetesrufinucha"
    alt_label:
      - "geonode:atlapetesrufinucha"
      - "geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36240
      sha256: "7467214279a2add0836473f2fd870846444953fa5afe2d176066348c9f2c9dea"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 817982
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55068
      sha256: "c266de590cd90f8db69b8a4e7b7c7bffe650346f86dad24f9ef45c83ab8171a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.108328, -18.174998, -63.674994, -14.333331]
---

# atlapetesrufinucha

Capa vectorial geonode:atlapetesrufinucha de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:atlapetesrufinucha`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 876
- **Extensión WGS84:** `[-69.108328, -18.174998, -63.674994, -14.333331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_atlapetesrufinucha`).
[^metadata]: Metadatos de geonode:atlapetesrufinucha en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_atlapetesrufinucha/datapackage.json`).
