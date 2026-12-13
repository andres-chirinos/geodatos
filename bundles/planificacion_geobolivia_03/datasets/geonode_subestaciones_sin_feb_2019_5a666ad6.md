---
type: "Dataset"
title: "Subestaciones del SIN Febrero (2019)"
description: "Información geoespacial de las subestaciones del Sistema Interconectado Nacional (SIN) de Bolivia para el 8 de Febrero de 2019, información obtenida del Viceministerio de Electricidad y Energías Alternativas que pertenece al Ministerio de Hidrocarburos y Energías, con datos de la gestión 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/metadata.json"
    title: "Metadatos de geonode:subestaciones_sin_feb_2019_5a666ad6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones del SIN Febrero (2019)"
    alt_label:
      - "geonode:subestaciones_sin_feb_2019_5a666ad6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16907
      sha256: "b3bb1704db28715b134564ea3597394f93649aeb3b2086630c10eab60ece9ccd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69880
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28246
      sha256: "caba7fbbf5818f756a42b7106b575274e0638c6578a041f9b131447f7638f03e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.067686, -62.641788, -13.747522]
---

# Subestaciones del SIN Febrero (2019)

Información geoespacial de las subestaciones del Sistema Interconectado Nacional (SIN) de Bolivia para el 8 de Febrero de 2019, información obtenida del Viceministerio de Electricidad y Energías Alternativas que pertenece al Ministerio de Hidrocarburos y Energías, con datos de la gestión 2019.

## Ficha técnica

- **Capa original:** `geonode:subestaciones_sin_feb_2019_5a666ad6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 246
- **Extensión WGS84:** `[-69.034084, -22.067686, -62.641788, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subestaciones_sin_feb_2019_5a666ad6`).
[^metadata]: Metadatos de geonode:subestaciones_sin_feb_2019_5a666ad6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subestaciones_sin_feb_2019_5a666ad6/datapackage.json`).
