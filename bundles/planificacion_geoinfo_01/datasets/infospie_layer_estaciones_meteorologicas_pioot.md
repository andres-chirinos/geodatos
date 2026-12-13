---
type: "Dataset"
title: "Estaciones Meteorológicas"
description: "El mapa presenta la distribución de las estaciones activas en el territorio nacional que miden variables atmosféricas y climáticas, como la temperatura, la humedad, la velocidad y dirección del viento entre otras."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_meteorologicas_pioot en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Meteorológicas"
    alt_label:
      - "infospie:layer_estaciones_meteorologicas_pioot"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45911
      sha256: "b8893b279b337e905ab062f96fb021d4e6cc14d940dfc3445778925706535a86"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 365960
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52859
      sha256: "728709d7a60411ec0163fe874674445536220b3600a22d81724fb6ca2804ad08"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.78611, -57.819167, -10.813773]
---

# Estaciones Meteorológicas

El mapa presenta la distribución de las estaciones activas en el territorio nacional que miden variables atmosféricas y climáticas, como la temperatura, la humedad, la velocidad y dirección del viento  entre otras.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_meteorologicas_pioot`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 404
- **Extensión WGS84:** `[-69.4864, -22.78611, -57.819167, -10.813773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_meteorologicas_pioot`).
[^metadata]: Metadatos de infospie:layer_estaciones_meteorologicas_pioot en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_meteorologicas_pioot/datapackage.json`).
