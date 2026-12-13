---
type: "Dataset"
title: "Comunidades sin autoidentificación indigena-originaria (2001)"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas, elaborado por la Universidad de Ginebra con datos del Censo Nacional de Población y Vivienda 2001."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/metadata.json"
    title: "Metadatos de geonode:aut_ninguno_95c8acaf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades sin autoidentificación indigena-originaria (2001)"
    alt_label:
      - "geonode:aut_ninguno_95c8acaf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8274862
      sha256: "4354cef75a4163e76061c57536d64697bd1e45e430f6672bb2c84bbe86cdc1be"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31256770
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6060590
      sha256: "7b1fea6ed96f850f9f1a1be670d2d5bad081372d7043f0053d92bb434470e816"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Comunidades sin autoidentificación indigena-originaria (2001)

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas, elaborado por la Universidad de Ginebra con datos del Censo Nacional de Población y Vivienda 2001.

## Ficha técnica

- **Capa original:** `geonode:aut_ninguno_95c8acaf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aut_ninguno_95c8acaf`).
[^metadata]: Metadatos de geonode:aut_ninguno_95c8acaf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aut_ninguno_95c8acaf/datapackage.json`).
