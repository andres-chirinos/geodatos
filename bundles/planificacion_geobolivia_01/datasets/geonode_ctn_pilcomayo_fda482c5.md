---
type: "Dataset"
title: "Área de gestión de la Cuenca del Río Pilcomayo"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/metadata.json"
    title: "Metadatos de geonode:ctn_pilcomayo_fda482c5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área de gestión de la Cuenca del Río Pilcomayo"
    alt_label:
      - "geonode:ctn_pilcomayo_fda482c5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1070838
      sha256: "ed52d4e418ad24d1aa50cf6090c700df7aa4152aa77f56d73de4cc81da63793a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2160453
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56738
      sha256: "2824f4f15e8c26df341aa1d9735a6266ebf9689fefde415ce167046450d74be1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.006318, -26.053112, -57.149308, -18.701649]
---

# Área de gestión de la Cuenca del Río Pilcomayo

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:ctn_pilcomayo_fda482c5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.006318, -26.053112, -57.149308, -18.701649]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ctn_pilcomayo_fda482c5`).
[^metadata]: Metadatos de geonode:ctn_pilcomayo_fda482c5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ctn_pilcomayo_fda482c5/datapackage.json`).
