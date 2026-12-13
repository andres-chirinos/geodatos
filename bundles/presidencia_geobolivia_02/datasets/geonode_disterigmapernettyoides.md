---
type: "Dataset"
title: "disterigmapernettyoides"
description: "Capa vectorial geonode:disterigmapernettyoides de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/metadata.json"
    title: "Metadatos de geonode:disterigmapernettyoides en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "disterigmapernettyoides"
    alt_label:
      - "geonode:disterigmapernettyoides"
      - "geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77736
      sha256: "d36c084c9c643c59c9a0f9fe01b9e0b24371524e877558b93fceb4eb8cba5279"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2010924
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94675
      sha256: "cc3bd3ca34b3a4346ac0be95bbebf807b56748315823d5d0bd4a56c01432187a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.816661, -17.899998, -64.208327, -10.749997]
---

# disterigmapernettyoides

Capa vectorial geonode:disterigmapernettyoides de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:disterigmapernettyoides`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2172
- **Extensión WGS84:** `[-75.816661, -17.899998, -64.208327, -10.749997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_disterigmapernettyoides`).
[^metadata]: Metadatos de geonode:disterigmapernettyoides en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_disterigmapernettyoides/datapackage.json`).
