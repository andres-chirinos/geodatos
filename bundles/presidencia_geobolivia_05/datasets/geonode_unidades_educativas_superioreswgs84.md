---
type: "Dataset"
title: "Mapa de Unidades Educativas de Nivel Superior del Municipio de La Paz"
description: "El mapa presenta información espacial de la distribución y localización de unidades educativas de nivel superior en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/metadata.json"
    title: "Metadatos de geonode:unidades_educativas_superioreswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Unidades Educativas de Nivel Superior del Municipio de La Paz"
    alt_label:
      - "geonode:unidades_educativas_superioreswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6611
      sha256: "1e01e690ad813637e7155ae60de718ce15db2e2becbb4fd8c1a9d3980665b8d7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18521
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18816
      sha256: "64ccfae1c75a1fa58746176a09bbeddd4dd008e43a92efa18ad8fa78a85bc7cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.1648, -16.541942, -68.045156, -16.475343]
---

# Mapa de Unidades Educativas de Nivel Superior del Municipio de La Paz

El mapa presenta información espacial de la distribución y localización de unidades educativas de nivel superior en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:unidades_educativas_superioreswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.1648, -16.541942, -68.045156, -16.475343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_unidades_educativas_superioreswgs84`).
[^metadata]: Metadatos de geonode:unidades_educativas_superioreswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_unidades_educativas_superioreswgs84/datapackage.json`).
