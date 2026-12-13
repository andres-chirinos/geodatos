---
type: "Dataset"
title: "Instrumentos de Administración y Ordenamiento Territorial del Área Urbana del Municipio de La Paz"
description: "EL mapa presenta información espacial de la localización de proyectos, donde se esta aplicando Instrumentos de Administración y Ordenamiento Territorial del Área Urbana del Municipio de La Paz Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/metadata.json"
    title: "Metadatos de geonode:piaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Instrumentos de Administración y Ordenamiento Territorial del Área Urbana del Municipio de La Paz"
    alt_label:
      - "geonode:piaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 107574
      sha256: "803a46201aff4b6c0bb86f76bc92ce82828c25ed145782f8dc047e51d025c2a6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 245195
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53328
      sha256: "24d1b9bfbef418225c6c6bf0fde4053675a9347f309415510329e1333a3db14b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152565, -16.609294, -68.017917, -16.42464]
---

# Instrumentos de Administración y Ordenamiento Territorial del Área Urbana del Municipio de La Paz

EL mapa presenta información espacial de la localización de proyectos, donde se esta aplicando Instrumentos de Administración y Ordenamiento Territorial del Área Urbana del Municipio de La Paz Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:piaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.152565, -16.609294, -68.017917, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_piaswgs84`).
[^metadata]: Metadatos de geonode:piaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_piaswgs84/datapackage.json`).
