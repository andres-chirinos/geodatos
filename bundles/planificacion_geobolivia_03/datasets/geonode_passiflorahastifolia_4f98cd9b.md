---
type: "Dataset"
title: "Passiflorahastifolia"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/metadata.json"
    title: "Metadatos de geonode:passiflorahastifolia_4f98cd9b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Passiflorahastifolia"
    alt_label:
      - "geonode:passiflorahastifolia_4f98cd9b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3221
      sha256: "6bee603e1a3fbf5e1ea29b6d80978009c0977f64a715fabfc1287788cbb93ebb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6216
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18853
      sha256: "a7107f92c4d2f182591afbbf7625e1782191fa9af2df2a1479de9f4ca6a0c56a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.633327, -16.366664, -67.558327, -16.274998]
---

# Passiflorahastifolia

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:passiflorahastifolia_4f98cd9b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-67.633327, -16.366664, -67.558327, -16.274998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_passiflorahastifolia_4f98cd9b`).
[^metadata]: Metadatos de geonode:passiflorahastifolia_4f98cd9b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_passiflorahastifolia_4f98cd9b/datapackage.json`).
