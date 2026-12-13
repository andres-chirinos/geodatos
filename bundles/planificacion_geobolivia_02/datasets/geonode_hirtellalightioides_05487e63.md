---
type: "Dataset"
title: "Hirtella lightioides"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/metadata.json"
    title: "Metadatos de geonode:hirtellalightioides_05487e63 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hirtella lightioides"
    alt_label:
      - "geonode:hirtellalightioides_05487e63"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10199
      sha256: "ccf81cc3272f82f56ccb513469b3b0e10dc6ed41966f675a5decb19434903bb9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 207122
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28296
      sha256: "ada2ce043d7610368ca7b160ca6da5354e442649d7888e9334ed93b2cd9b65ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.408328, -16.699998, -65.774994, -11.124997]
---

# Hirtella lightioides

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:hirtellalightioides_05487e63`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 200
- **Extensión WGS84:** `[-71.408328, -16.699998, -65.774994, -11.124997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hirtellalightioides_05487e63`).
[^metadata]: Metadatos de geonode:hirtellalightioides_05487e63 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hirtellalightioides_05487e63/datapackage.json`).
