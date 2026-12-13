---
type: "Dataset"
title: "S19 20 2010"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/metadata.json"
    title: "Metadatos de geonode:s19_20_2010_b8ad0cd2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "S19 20 2010"
    alt_label:
      - "geonode:s19_20_2010_b8ad0cd2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 334759
      sha256: "40dc8467c79de8131127e559cc75e87f430e2c665c7129e4499453e3e4c1dc97"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1075853
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99193
      sha256: "09a8fc3a35597e5918b01791e202970fe9cf1233f080e9f24d4e089040057e21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.632216, -25.0, -66.0, -20.0]
---

# S19 20 2010

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:s19_20_2010_b8ad0cd2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-70.632216, -25.0, -66.0, -20.0]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_s19_20_2010_b8ad0cd2`).
[^metadata]: Metadatos de geonode:s19_20_2010_b8ad0cd2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_s19_20_2010_b8ad0cd2/datapackage.json`).
