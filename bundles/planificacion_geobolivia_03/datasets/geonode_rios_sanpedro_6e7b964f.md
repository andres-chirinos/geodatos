---
type: "Dataset"
title: "Ríos San Pedro"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/metadata.json"
    title: "Metadatos de geonode:rios_sanpedro_6e7b964f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos San Pedro"
    alt_label:
      - "geonode:rios_sanpedro_6e7b964f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81831
      sha256: "1f4ecb5a3963dcf2d0eff568f572dd21fde66d444c37212e02c6302cda1fa364"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 205974
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76342
      sha256: "e6241358ae1b9f98793ba1e27f8246579f8e1b9b1ef30334e643b0c4193c661d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.230273, -16.964612, -63.219556, -16.042758]
---

# Ríos San Pedro

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:rios_sanpedro_6e7b964f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-64.230273, -16.964612, -63.219556, -16.042758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_sanpedro_6e7b964f`).
[^metadata]: Metadatos de geonode:rios_sanpedro_6e7b964f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_sanpedro_6e7b964f/datapackage.json`).
