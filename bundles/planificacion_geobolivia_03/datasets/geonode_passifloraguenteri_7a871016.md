---
type: "Dataset"
title: "Passifloraguenteri"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/metadata.json"
    title: "Metadatos de geonode:passifloraguenteri_7a871016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Passifloraguenteri"
    alt_label:
      - "geonode:passifloraguenteri_7a871016"
      - "geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3006
      sha256: "9709989a734b245d24e9297b059577b1908a2e377ab7d2c0684c8f26226418ab"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3644
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19086
      sha256: "4c3f35d1df74fb409fedebcfef4f4bb9ae3cdd2fc2f07b1a8483c83f14d09425"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.308328, -15.424998, -68.216661, -15.333331]
---

# Passifloraguenteri

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:passifloraguenteri_7a871016`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.308328, -15.424998, -68.216661, -15.333331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passifloraguenteri_7a871016`).
[^metadata]: Metadatos de geonode:passifloraguenteri_7a871016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passifloraguenteri_7a871016/datapackage.json`).
