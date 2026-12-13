---
type: "Dataset"
title: "Locales educativos del Estado Plurinacional de Bolivia (2008)"
description: "Información geográfica de los Locales Educativos ( escuelas, colegios y centros educativos ) georeferenciados representados por puntos. Esta información fue recopilada y construida en base a planos preimpresos con ayuda de los Directores Distritales de Educación a nivel nacional y el Instituto Naci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/metadata.json"
    title: "Metadatos de geonode:estabeducativos_d2db9025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Locales educativos del Estado Plurinacional de Bolivia (2008)"
    alt_label:
      - "geonode:estabeducativos_d2db9025"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1118973
      sha256: "8fe3f434a7baed84a152953f837d8ac672b8690ba4c6b4e4890ca75e50e41aae"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7707368
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 255264
      sha256: "81d054c2c709f19d0585cfb0c48d068ede5ac1bfd9ebb53996db251f9ce97448"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.565384, -22.851395, -57.712622, -10.015068]
---

# Locales educativos del Estado Plurinacional de Bolivia (2008)

Información geográfica de los Locales Educativos ( escuelas, colegios y centros educativos ) georeferenciados representados por puntos. Esta información fue recopilada y construida en base a planos preimpresos con ayuda de los Directores Distritales de Educación a nivel nacional y el Instituto Nacional de Estadística(INE). Para este trabajo no se llegó a la etapa de validación de datos y por tanto ésta información debe ser considerada como referencial. La versión que se presenta corresponde al levantamiento de la gestión 2008 al 95%

## Ficha técnica

- **Capa original:** `geonode:estabeducativos_d2db9025`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14737
- **Extensión WGS84:** `[-69.565384, -22.851395, -57.712622, -10.015068]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estabeducativos_d2db9025`).
[^metadata]: Metadatos de geonode:estabeducativos_d2db9025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estabeducativos_d2db9025/datapackage.json`).
