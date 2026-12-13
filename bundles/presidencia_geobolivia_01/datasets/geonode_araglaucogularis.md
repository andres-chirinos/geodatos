---
type: "Dataset"
title: "araglaucogularis"
description: "Capa vectorial geonode:araglaucogularis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/metadata.json"
    title: "Metadatos de geonode:araglaucogularis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "araglaucogularis"
    alt_label:
      - "geonode:araglaucogularis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10580
      sha256: "54cb85f65caab3b0554277f789cebd89cf5555c269ad01e0233d186f25f4e08a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 186322
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29263
      sha256: "2464bbb34515467eb657ba983531e22055b44f16b481df63f6add35ed8cadef2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.666661, -15.666664, -64.091661, -13.474998]
---

# araglaucogularis

Capa vectorial geonode:araglaucogularis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:araglaucogularis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 196
- **Extensión WGS84:** `[-66.666661, -15.666664, -64.091661, -13.474998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_araglaucogularis`).
[^metadata]: Metadatos de geonode:araglaucogularis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_araglaucogularis/datapackage.json`).
