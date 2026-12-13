---
type: "Dataset"
title: "Unidades Educativas en el Municipio de La Paz_ 2013"
description: "El mapa muestra información del sistema Educativo que está compuesto por tres tipos de instituciones educativas: fiscales, privadas y de convenio, en sus niveles preescolar, primario, secundario, superior y especializado en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/metadata.json"
    title: "Metadatos de geonode:unidades_educativaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Educativas en el Municipio de La Paz_ 2013"
    alt_label:
      - "geonode:unidades_educativaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29234
      sha256: "4a5f6584a07e8c97295ada70ca741e7d81287dc4648faa28e02a99461e99f409"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 156585
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26909
      sha256: "c09f66d753da9cc0b12ad8a0a8f693429432273c32bfdc44363e046b5e1c6331"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1678, -16.580381, -67.65916, -15.788703]
---

# Unidades Educativas en el Municipio de La Paz_ 2013

El mapa muestra información del sistema Educativo que está compuesto por tres tipos de instituciones educativas: fiscales, privadas y de convenio, en sus niveles preescolar, primario, secundario, superior y especializado en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:unidades_educativaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 397
- **Extensión WGS84:** `[-68.1678, -16.580381, -67.65916, -15.788703]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativaswgs84`).
[^metadata]: Metadatos de geonode:unidades_educativaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativaswgs84/datapackage.json`).
