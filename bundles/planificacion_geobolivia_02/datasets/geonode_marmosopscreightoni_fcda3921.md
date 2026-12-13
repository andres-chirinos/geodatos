---
type: "Dataset"
title: "Marmosopscreightoni"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/metadata.json"
    title: "Metadatos de geonode:marmosopscreightoni_fcda3921 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Marmosopscreightoni"
    alt_label:
      - "geonode:marmosopscreightoni_fcda3921"
      - "geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65688
      sha256: "7a0ffd9d7b249b502967bf09d70cf17cac66fb357af0ebfd0f4191a3697a5065"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1352025
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72293
      sha256: "d7df78fe16b1af2627a2741361f1385a84658545f3b1ea0a74b4d26534ff99e0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.658328, -17.633331, -64.708327, -12.349998]
---

# Marmosopscreightoni

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:marmosopscreightoni_fcda3921`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2380
- **Extensión WGS84:** `[-73.658328, -17.633331, -64.708327, -12.349998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_marmosopscreightoni_fcda3921`).
[^metadata]: Metadatos de geonode:marmosopscreightoni_fcda3921 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_marmosopscreightoni_fcda3921/datapackage.json`).
