---
type: "Dataset"
title: "Pac ent 03"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/metadata.json"
    title: "Metadatos de geonode:pac_ent_03_c8444c0c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pac ent 03"
    alt_label:
      - "geonode:pac_ent_03_c8444c0c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12320
      sha256: "672d0674ee303f713be513a772fb10a0f4d8caf99c8c42f6866aaf107e0ceb23"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39752
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25770
      sha256: "111e0bde897d0a95a7ea7f394fb93a00e322d24de620341e907b9698b81ab654"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.774249, -22.73413, -57.801591, -10.8115]
---

# Pac ent 03

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pac_ent_03_c8444c0c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.774249, -22.73413, -57.801591, -10.8115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pac_ent_03_c8444c0c`).
[^metadata]: Metadatos de geonode:pac_ent_03_c8444c0c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pac_ent_03_c8444c0c/datapackage.json`).
