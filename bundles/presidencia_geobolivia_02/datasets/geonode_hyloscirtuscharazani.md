---
type: "Dataset"
title: "hyloscirtuscharazani"
description: "Capa vectorial geonode:hyloscirtuscharazani de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/metadata.json"
    title: "Metadatos de geonode:hyloscirtuscharazani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hyloscirtuscharazani"
    alt_label:
      - "geonode:hyloscirtuscharazani"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3350
      sha256: "5819aa00473ac338049ce1a6e172621cf0a2a7fbe6f7f13c9b3fd44a1d61e67b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15728
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23035
      sha256: "814c5f13c978a9300e78adae97564d8bc4979d2559f22425539e1f5df3d2ed33"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.049994, -15.249998, -68.899994, -15.083331]
---

# hyloscirtuscharazani

Capa vectorial geonode:hyloscirtuscharazani de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hyloscirtuscharazani`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.049994, -15.249998, -68.899994, -15.083331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hyloscirtuscharazani`).
[^metadata]: Metadatos de geonode:hyloscirtuscharazani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hyloscirtuscharazani/datapackage.json`).
