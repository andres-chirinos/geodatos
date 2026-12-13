---
type: "Dataset"
title: "Límites municipales de Bolivia (1996)"
description: "Información geoespacial que define 311 municipios en que se divide el territorio nacional, estas unidades politico-administrativas corresponden al tercer nivel de división administrativa en Bolivia, que mediante agrupación conforman las provincias. Publicado en 2008 por el Centro de Análisis Espaci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/metadata.json"
    title: "Metadatos de geonode:municipios1996_5fd19467 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites municipales de Bolivia (1996)"
    alt_label:
      - "geonode:municipios1996_5fd19467"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2219198
      sha256: "424c74853e2a544d13abec8f9a2b28cf70b0f1f9024e1806afc539ccb3f32df1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7410732
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 731427
      sha256: "2ce9f56260bd113f52a21093873dbe9ecf532a7bbc060db733c41110ea2e3334"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.649732, -22.902938, -57.45065, -9.665572]
---

# Límites municipales de Bolivia (1996)

Información geoespacial que define 311 municipios en que se divide el territorio nacional, estas unidades politico-administrativas corresponden al tercer nivel de división administrativa en Bolivia, que mediante agrupación conforman las provincias. Publicado en 2008 por el Centro de Análisis Espacial IE - UMSA y posteriormente por la Universidad de Texas, en base a información del último censo del Instituto Nacional de Estadísticas (INE) del periodo 1992-1996.

## Ficha técnica

- **Capa original:** `geonode:municipios1996_5fd19467`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 312
- **Extensión WGS84:** `[-69.649732, -22.902938, -57.45065, -9.665572]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios1996_5fd19467`).
[^metadata]: Metadatos de geonode:municipios1996_5fd19467 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios1996_5fd19467/datapackage.json`).
