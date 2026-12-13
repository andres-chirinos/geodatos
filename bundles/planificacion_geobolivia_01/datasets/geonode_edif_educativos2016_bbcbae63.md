---
type: "Dataset"
title: "Establecimientos Educativos del Estado Plurinacional de Bolivia (2016)"
description: "Información geográfica de la ubicación de establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2016, ésta información debe ser considerada…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/metadata.json"
    title: "Metadatos de geonode:edif_educativos2016_bbcbae63 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos Educativos del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:edif_educativos2016_bbcbae63"
      - "geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1204775
      sha256: "c7db613b68e84728e53ed608474978233bac37e2b0edfc472e80958f52a50c60"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6578266
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 266065
      sha256: "1a99b6a7b42df303b87a03701a9698113ec13821c61917d5f278ebcaeed75b86"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564775, -22.851759, -57.705266, -10.058105]
---

# Establecimientos Educativos del Estado Plurinacional de Bolivia (2016)

Información geográfica de la ubicación de establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2016, ésta información debe ser considerada como referencial.

## Ficha técnica

- **Capa original:** `geonode:edif_educativos2016_bbcbae63`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15749
- **Extensión WGS84:** `[-69.564775, -22.851759, -57.705266, -10.058105]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_edif_educativos2016_bbcbae63`).
[^metadata]: Metadatos de geonode:edif_educativos2016_bbcbae63 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_edif_educativos2016_bbcbae63/datapackage.json`).
