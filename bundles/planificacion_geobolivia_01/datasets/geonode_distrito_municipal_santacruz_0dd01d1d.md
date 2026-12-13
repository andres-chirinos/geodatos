---
type: "Dataset"
title: "Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia"
description: "Información geoespacial de los límites referenciales de los distritos municipales de Santa Cruz de la Sierra del departamento de Santa Cruz, se observa los 16 distritos urbanos y rurales."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/metadata.json"
    title: "Metadatos de geonode:distrito_municipal_santacruz_0dd01d1d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia"
    alt_label:
      - "geonode:distrito_municipal_santacruz_0dd01d1d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19016
      sha256: "04045c3d954f77f2a13e704cffe663a5a1ddd6992e0af3d4b46c8758c53f57b4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54248
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46818
      sha256: "c0e616df7cfd7b773edae65d96083e40971b1e3a9c79ae81cf6911964fc690ac"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.259414, -17.914144, -63.041762, -17.673558]
---

# Distritos Municipales de Santa Cruz de la Sierra Departamento de Santa Cruz, Bolivia

Información geoespacial de los límites referenciales de los distritos municipales de Santa Cruz de la Sierra del departamento de Santa Cruz, se observa los 16 distritos urbanos y rurales.

## Ficha técnica

- **Capa original:** `geonode:distrito_municipal_santacruz_0dd01d1d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-63.259414, -17.914144, -63.041762, -17.673558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distrito_municipal_santacruz_0dd01d1d`).
[^metadata]: Metadatos de geonode:distrito_municipal_santacruz_0dd01d1d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distrito_municipal_santacruz_0dd01d1d/datapackage.json`).
