---
type: "Dataset"
title: "Departamentos bolivia"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/metadata.json"
    title: "Metadatos de geonode:departamentos_bolivia_d2de9839 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Departamentos bolivia"
    alt_label:
      - "geonode:departamentos_bolivia_d2de9839"
      - "geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836763
      sha256: "2baba3d1595ae94f75dedc25caa65f6238d148be4a201ff511b38a18dbf6ae44"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084205
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 430110
      sha256: "5fb633462fc49caa2be9f774c01d8233df5496098f8db274d7c04d8fe2fe0964"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Departamentos bolivia

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:departamentos_bolivia_d2de9839`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_bolivia_d2de9839`).
[^metadata]: Metadatos de geonode:departamentos_bolivia_d2de9839 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_bolivia_d2de9839/datapackage.json`).
