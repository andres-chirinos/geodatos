---
type: "Dataset"
title: "Centropogonbangii"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/metadata.json"
    title: "Metadatos de geonode:centropogonbangii_0ec7857e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centropogonbangii"
    alt_label:
      - "geonode:centropogonbangii_0ec7857e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2271
      sha256: "bf4d56fedb2ea307beeaf83b4b2372a02bd0d874ddfdfede86f22d78d2f52790"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1564
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16970
      sha256: "fb81848494138c4d87eece9a68b160ba929400f889522961c9258e5266ef8cb3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.749994, -16.374998, -67.741661, -16.358331]
---

# Centropogonbangii

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:centropogonbangii_0ec7857e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.749994, -16.374998, -67.741661, -16.358331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonbangii_0ec7857e`).
[^metadata]: Metadatos de geonode:centropogonbangii_0ec7857e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonbangii_0ec7857e/datapackage.json`).
