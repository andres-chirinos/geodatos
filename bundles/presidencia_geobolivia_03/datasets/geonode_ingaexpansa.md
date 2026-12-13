---
type: "Dataset"
title: "ingaexpansa"
description: "Capa vectorial geonode:ingaexpansa de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/metadata.json"
    title: "Metadatos de geonode:ingaexpansa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ingaexpansa"
    alt_label:
      - "geonode:ingaexpansa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93821
      sha256: "724dda793229bf28e4fd8c16acd98fc248e84e13424c07c997562cb71a8a2e95"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2804608
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 160557
      sha256: "98f8b487ef5009c074f073f2e0af5199d1b4d5a493b05cc2808bff8d6021303c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.366661, -17.049998, -65.983327, -13.574998]
---

# ingaexpansa

Capa vectorial geonode:ingaexpansa de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ingaexpansa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3536
- **Extensión WGS84:** `[-69.366661, -17.049998, -65.983327, -13.574998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaexpansa`).
[^metadata]: Metadatos de geonode:ingaexpansa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaexpansa/datapackage.json`).
