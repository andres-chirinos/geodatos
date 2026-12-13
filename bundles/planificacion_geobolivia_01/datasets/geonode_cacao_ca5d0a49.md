---
type: "Dataset"
title: "Cacao"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/metadata.json"
    title: "Metadatos de geonode:cacao_ca5d0a49 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cacao"
    alt_label:
      - "geonode:cacao_ca5d0a49"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 126973
      sha256: "162a0e3911065006f3385c7d468c51223dda0207bbd78cebbbd585c1114e69fb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 369404
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63378
      sha256: "ccc0dfed9db05af8e990fe7416b159ba66c7e7f744140f645745cfde6b9c3070"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.862381, -16.380915, -66.803, -14.922085]
---

# Cacao

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:cacao_ca5d0a49`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.862381, -16.380915, -66.803, -14.922085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cacao_ca5d0a49`).
[^metadata]: Metadatos de geonode:cacao_ca5d0a49 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cacao_ca5d0a49/datapackage.json`).
