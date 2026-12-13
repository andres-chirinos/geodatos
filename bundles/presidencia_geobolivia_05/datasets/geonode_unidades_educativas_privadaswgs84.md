---
type: "Dataset"
title: "Unidades Educativas Privadas en el Municipio de La Paz"
description: "Información geográfica de la distribución y localización de las uniddes educativas privadas (Colegios, Universidades, Institutos), en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/metadata.json"
    title: "Metadatos de geonode:unidades_educativas_privadaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Educativas Privadas en el Municipio de La Paz"
    alt_label:
      - "geonode:unidades_educativas_privadaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12649
      sha256: "70fed733f3b5ec4c8acab8ea30e3db2a622ea1a543afec5a008803f09621e7ad"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51646
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21818
      sha256: "4a6c381790c07074d073a573d57fd1b56d91693c2017e474843a0621673ee7cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165811, -16.549772, -68.037699, -16.092158]
---

# Unidades Educativas Privadas en el Municipio de La Paz

Información geográfica de la distribución y localización de las uniddes educativas privadas (Colegios, Universidades, Institutos), en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:unidades_educativas_privadaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 138
- **Extensión WGS84:** `[-68.165811, -16.549772, -68.037699, -16.092158]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_privadaswgs84`).
[^metadata]: Metadatos de geonode:unidades_educativas_privadaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_privadaswgs84/datapackage.json`).
