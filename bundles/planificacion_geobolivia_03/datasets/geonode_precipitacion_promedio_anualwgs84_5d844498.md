---
type: "Dataset"
title: "Precipitación Promedio Anual del Municipio de La Paz (2013)"
description: "Información geoespacial de las características del comportamiento atmosférico, representada por isoyetas que son isolíneas que une los puntos, que presentan la misma precipitación en la unidad de tiempo considerada, tal como se muestra en el promedio anual de precipitación medidos en milímetros de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/metadata.json"
    title: "Metadatos de geonode:precipitacion_promedio_anualwgs84_5d844498 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Precipitación Promedio Anual del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:precipitacion_promedio_anualwgs84_5d844498"
      - "geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36979
      sha256: "530433165cd7c7fb70bffd67cc019312f46a4d71e2cf8539eb4cd8b496be59a4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99278
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44133
      sha256: "d2b0920a988e132747d3fdd11cd1400f8b771af942fa7a889f8e09b4062d2053"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.661834, -67.623581, -15.496617]
---

# Precipitación Promedio Anual del Municipio de La Paz (2013)

Información geoespacial de las características del comportamiento atmosférico, representada por isoyetas que son isolíneas que une los puntos, que presentan la misma precipitación en la unidad de tiempo considerada, tal como se muestra en el promedio anual de precipitación medidos en milímetros de agua (mm), en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:precipitacion_promedio_anualwgs84_5d844498`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.261256, -16.661834, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_promedio_anualwgs84_5d844498`).
[^metadata]: Metadatos de geonode:precipitacion_promedio_anualwgs84_5d844498 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_promedio_anualwgs84_5d844498/datapackage.json`).
