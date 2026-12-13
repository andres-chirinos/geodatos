---
type: "Dataset"
title: "platano"
description: "Capa vectorial geonode:platano de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_platano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_platano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/metadata.json"
    title: "Metadatos de geonode:platano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "platano"
    alt_label:
      - "geonode:platano"
      - "geodatosbolivia_presidencia_geobolivia_geonode_platano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_platano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2747566
      sha256: "9f1092f793edac37021d7fb2768fd1092b70a7bcf0e8f878fcbc0b273ca70128"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_platano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7999632
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_platano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 524759
      sha256: "186cbe923f983cc0925cfcb87f7af5ffda02cf959a68007e4cc6de334ab0e4be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575003, -20.535036, -57.636725, -9.66952]
---

# platano

Capa vectorial geonode:platano de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:platano`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_platano`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_platano)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 79
- **Extensión WGS84:** `[-69.575003, -20.535036, -57.636725, -9.66952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_platano) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_platano`).
[^metadata]: Metadatos de geonode:platano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_platano/datapackage.json`).
