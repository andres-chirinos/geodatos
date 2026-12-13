---
type: "Dataset"
title: "aphelandramacrosiphon"
description: "Capa vectorial geonode:aphelandramacrosiphon de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/metadata.json"
    title: "Metadatos de geonode:aphelandramacrosiphon en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aphelandramacrosiphon"
    alt_label:
      - "geonode:aphelandramacrosiphon"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51947
      sha256: "92f5302dce38d44628b110bce2e30d9a1227118e2506b073fde4aff9ec0653c1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1157304
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71819
      sha256: "dd17bae72371eaba31ae5f1fde21a732dccd854f0df97b73953d76572f03ab7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.116661, -17.708331, -64.274994, -12.949998]
---

# aphelandramacrosiphon

Capa vectorial geonode:aphelandramacrosiphon de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:aphelandramacrosiphon`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1752
- **Extensión WGS84:** `[-71.116661, -17.708331, -64.274994, -12.949998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aphelandramacrosiphon`).
[^metadata]: Metadatos de geonode:aphelandramacrosiphon en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aphelandramacrosiphon/datapackage.json`).
