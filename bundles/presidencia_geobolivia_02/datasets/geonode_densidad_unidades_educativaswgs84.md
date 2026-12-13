---
type: "Dataset"
title: "Densidad de Unidades Educativas en el Municipio de La Paz"
description: "El mapa presenta información de sobre la densidad de unidades educativas que existe en el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/metadata.json"
    title: "Metadatos de geonode:densidad_unidades_educativaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad de Unidades Educativas en el Municipio de La Paz"
    alt_label:
      - "geonode:densidad_unidades_educativaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7222
      sha256: "88522fc0ad30fba9a5ef59a8dbbcf250d2520b7cabc46d0495716841f9736046"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18600
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26468
      sha256: "2626162eb96b99fac871de5cedb654447b6aa82c40e29c0b5ac050ee569b4c6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17239, -16.582368, -67.651725, -15.787049]
---

# Densidad de Unidades Educativas en el Municipio de La Paz

El mapa presenta información de sobre la densidad de unidades educativas que existe en el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_unidades_educativaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.17239, -16.582368, -67.651725, -15.787049]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_unidades_educativaswgs84`).
[^metadata]: Metadatos de geonode:densidad_unidades_educativaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_unidades_educativaswgs84/datapackage.json`).
