---
type: "Dataset"
title: "Capitales municipales"
description: "El mapa muestra la ubicación de las capitales municipales a nivel nacional, representadas en forma de puntos."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/metadata.json"
    title: "Metadatos de infospie:layer_capitales_municipales_85hy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitales municipales"
    alt_label:
      - "infospie:layer_capitales_municipales_85hy"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23642
      sha256: "7648c73d4be873ed0f818e929c2583ecb4bb36b983ca87ca438979b68a7855c0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87573
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30703
      sha256: "9db9f26ce1dcf45f55ccdfc6576deca96e1a3794204f4077b4cd001bc1cc82d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567313, -22.733069, -57.716281, -10.0592]
---

# Capitales municipales

El mapa muestra la ubicación de las capitales municipales a nivel nacional, representadas en forma de puntos.

## Ficha técnica

- **Capa original:** `infospie:layer_capitales_municipales_85hy`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.567313, -22.733069, -57.716281, -10.0592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_85hy`).
[^metadata]: Metadatos de infospie:layer_capitales_municipales_85hy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_85hy/datapackage.json`).
