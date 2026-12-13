---
type: "Dataset"
title: "Mapa de Conexiones Físicas Binacionales Sudamérica COSIPLAN, 2015"
description: "Puntos que representan la ubicación geográfica de conexiones físicas binacionales (puentes, túneles)."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_conexiones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_conexiones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/metadata.json"
    title: "Metadatos de geonode:conexiones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Conexiones Físicas Binacionales Sudamérica COSIPLAN, 2015"
    alt_label:
      - "geonode:conexiones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_conexiones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_conexiones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7003
      sha256: "4ed61f2f6430861f466f17d2ff30d0a9796db2daddd2fa79d7e0a8faddac2ebb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_conexiones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13846
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_conexiones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23653
      sha256: "e39161ca30b01aba631be78fa673250453ffbf8abc69bd5231c31bf7369102fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.462498, -33.747174, -51.799697, 8.365589]
---

# Mapa de Conexiones Físicas Binacionales Sudamérica COSIPLAN, 2015

Puntos que representan la ubicación geográfica de conexiones físicas binacionales (puentes, túneles).

## Ficha técnica

- **Capa original:** `geonode:conexiones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_conexiones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_conexiones)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-72.462498, -33.747174, -51.799697, 8.365589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_conexiones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_conexiones`).
[^metadata]: Metadatos de geonode:conexiones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conexiones/datapackage.json`).
