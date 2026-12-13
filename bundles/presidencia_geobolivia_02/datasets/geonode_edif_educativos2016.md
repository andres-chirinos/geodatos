---
type: "Dataset"
title: "Establecimientos Educativos del Estado Plurinacional de Bolivia_ 2016"
description: "Información geográfica de la ubicación de establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2016, ésta información debe ser considerada…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/metadata.json"
    title: "Metadatos de geonode:edif_educativos2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos Educativos del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:edif_educativos2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1380073
      sha256: "33b20713cf9a9bcb269a001795ab7416c54a79269e962dd3d962096e6af49b8e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6290141
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 266063
      sha256: "0153059cb52eb37a937a788e36cb667f2f2b502669ea6e7162f1763d40391068"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564775, -22.851759, -57.705266, -10.058105]
---

# Establecimientos Educativos del Estado Plurinacional de Bolivia_ 2016

Información geográfica de la ubicación de establecimientos educativos (escuelas, colegios y centros educativos) en el territorio nacional. Elaborado por el Ministerio de Educación en base a la georeferenciación de puntos con datos actualizados a abril de 2016, ésta información debe ser considerada como referencial.

## Ficha técnica

- **Capa original:** `geonode:edif_educativos2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15749
- **Extensión WGS84:** `[-69.564775, -22.851759, -57.705266, -10.058105]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_edif_educativos2016`).
[^metadata]: Metadatos de geonode:edif_educativos2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_edif_educativos2016/datapackage.json`).
