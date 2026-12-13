---
type: "Dataset"
title: "Municipios con Ley de Delimitación Aprobada, Bolivia (2020)"
description: "Información geoespacial de los municipios que tienen ley de delimitación aprobada en el territorio nacional, corresponde a los límites intradepartamentales del país. Información proporcionada por el Viceministerio de Autonomías que pertenece al Ministerio de la Presidencia en fecha julio del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/metadata.json"
    title: "Metadatos de geonode:limites_intradepartamentales_va_1ae5c7aa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios con Ley de Delimitación Aprobada, Bolivia (2020)"
    alt_label:
      - "geonode:limites_intradepartamentales_va_1ae5c7aa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 707556
      sha256: "cf2054978d771c42213cf3a0ea1d451634d07e21e7a0a746aca40aca8955f2ae"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1431967
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80320
      sha256: "1e921edfa289063e15310ef1c3d8ea6db633317e20e7e6e896c8a2a1843e5a93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.320217, -20.765993, -57.940775, -15.117533]
---

# Municipios con Ley de Delimitación Aprobada, Bolivia (2020)

Información geoespacial de los municipios que tienen ley de delimitación aprobada en el territorio nacional, corresponde a los límites intradepartamentales del país. Información proporcionada por el Viceministerio de Autonomías que pertenece al Ministerio de la Presidencia en fecha julio del 2020.

## Ficha técnica

- **Capa original:** `geonode:limites_intradepartamentales_va_1ae5c7aa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 132
- **Extensión WGS84:** `[-69.320217, -20.765993, -57.940775, -15.117533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_limites_intradepartamentales_va_1ae5c7aa`).
[^metadata]: Metadatos de geonode:limites_intradepartamentales_va_1ae5c7aa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_limites_intradepartamentales_va_1ae5c7aa/datapackage.json`).
