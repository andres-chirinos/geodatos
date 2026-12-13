---
type: "Dataset"
title: "dasyproctakalinowskii"
description: "Capa vectorial geonode:dasyproctakalinowskii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/metadata.json"
    title: "Metadatos de geonode:dasyproctakalinowskii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "dasyproctakalinowskii"
    alt_label:
      - "geonode:dasyproctakalinowskii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 205341
      sha256: "fb2fb6c98451ba58450256ddea5beb22a245d5b89398e54bbaff29a6c6088df7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5235548
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231584
      sha256: "de1e2386bb6121d43200fb471f289ea6288e1c07e721a97df8881437f83dd419"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.441661, -18.066664, -63.816661, -5.466664]
---

# dasyproctakalinowskii

Capa vectorial geonode:dasyproctakalinowskii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:dasyproctakalinowskii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7900
- **Extensión WGS84:** `[-78.441661, -18.066664, -63.816661, -5.466664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_dasyproctakalinowskii`).
[^metadata]: Metadatos de geonode:dasyproctakalinowskii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_dasyproctakalinowskii/datapackage.json`).
