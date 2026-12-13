---
type: "Dataset"
title: "Autorizaciones Transitorias Especiales"
description: "El mapa presenta información geoespacial de los predios con Autorizaciones Transitorias Especiales (ATE), son derechos exclusivos de aprovechamiento de recursos forestales en un área específicamente delimitada de tierras fiscales para el aprovechamiento forestal."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/metadata.json"
    title: "Metadatos de infospie:layer_autorizaciones_transitorias_especiales_8rszs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Autorizaciones Transitorias Especiales"
    alt_label:
      - "infospie:layer_autorizaciones_transitorias_especiales_8rszs"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 139187
      sha256: "e663450ec20c73ea1f1ba1ecea65b81787ab53e49c7527976138dfc438c6b75d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 513624
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59163
      sha256: "e8895911827441c53860e074090ff103f3c2a39a73ac82e24ed02cfe5fcd6bfb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794181]
---

# Autorizaciones Transitorias Especiales

El mapa presenta información geoespacial de los predios con Autorizaciones Transitorias Especiales (ATE), son derechos exclusivos de aprovechamiento de recursos forestales en un área específicamente delimitada de tierras fiscales para el aprovechamiento forestal.

## Ficha técnica

- **Capa original:** `infospie:layer_autorizaciones_transitorias_especiales_8rszs`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 194
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_autorizaciones_transitorias_especiales_8rszs`).
[^metadata]: Metadatos de infospie:layer_autorizaciones_transitorias_especiales_8rszs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_autorizaciones_transitorias_especiales_8rszs/datapackage.json`).
