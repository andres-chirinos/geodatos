---
type: "Dataset"
title: "Mapa de Precipitación Promedio Anual del Municipio de La Paz"
description: "El mapa presenta información de las características del comportamiento atmosférico, representada por isoyetas que son isolíneas que une los puntos, que presentan la misma precipitación en la unidad de tiempo considerada, tal como se muestra en el promedio anual de precipitación medidos en milímetro…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/metadata.json"
    title: "Metadatos de geonode:precipitacion_promedio_anualwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Precipitación Promedio Anual del Municipio de La Paz"
    alt_label:
      - "geonode:precipitacion_promedio_anualwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43609
      sha256: "b236b999a2a160b7f1e6af690ed7a282b88c6a7c8f41e19d8c44d673e01a8436"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98685
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44087
      sha256: "144197a6ebfe3a552b7e5271480d5910eebebc982d8970a085d41bb080d601b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Mapa de Precipitación Promedio Anual del Municipio de La Paz

El mapa presenta información de las características del comportamiento atmosférico, representada por isoyetas que son isolíneas que une los puntos, que presentan la misma precipitación en la unidad de tiempo considerada, tal como se muestra en el promedio anual de precipitación medidos en milímetros de agua (mm), en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:precipitacion_promedio_anualwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_precipitacion_promedio_anualwgs84`).
[^metadata]: Metadatos de geonode:precipitacion_promedio_anualwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_precipitacion_promedio_anualwgs84/datapackage.json`).
