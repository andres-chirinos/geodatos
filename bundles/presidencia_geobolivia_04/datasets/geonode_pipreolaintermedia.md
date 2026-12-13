---
type: "Dataset"
title: "pipreolaintermedia"
description: "Capa vectorial geonode:pipreolaintermedia de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/metadata.json"
    title: "Metadatos de geonode:pipreolaintermedia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pipreolaintermedia"
    alt_label:
      - "geonode:pipreolaintermedia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 140616
      sha256: "677efe67ecb63779da31908a29f5810dceb3d99671e1e382a7e42453e1c3d7bf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3226752
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144267
      sha256: "834007b7379c51c18558393845e9e0e5ac9c549fc440aa10483abfa989a0050f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.249995, -18.099998, -63.791661, -7.966664]
---

# pipreolaintermedia

Capa vectorial geonode:pipreolaintermedia de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pipreolaintermedia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4308
- **Extensión WGS84:** `[-77.249995, -18.099998, -63.791661, -7.966664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pipreolaintermedia`).
[^metadata]: Metadatos de geonode:pipreolaintermedia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pipreolaintermedia/datapackage.json`).
