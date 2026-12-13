---
type: "Dataset"
title: "Pozos petroleros"
description: "El mapa muestra la ubicación de los pozos petroleros en territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/metadata.json"
    title: "Metadatos de infospie:layer_pozos_petroleros_utphnk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos petroleros"
    alt_label:
      - "infospie:layer_pozos_petroleros_utphnk"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3813
      sha256: "74733893cfac5180d427b043d336d170a7068eeb9021c6adca81d04e233c48b1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6108
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21492
      sha256: "87ed7d58392cf34fd616914b4f3c7ffde195e803794ae9826e6f1d941774bec1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.034079, -21.959865, -63.071473, -16.866247]
---

# Pozos petroleros

El mapa muestra la ubicación de los pozos petroleros en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_pozos_petroleros_utphnk`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-64.034079, -21.959865, -63.071473, -16.866247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_petroleros_utphnk`).
[^metadata]: Metadatos de infospie:layer_pozos_petroleros_utphnk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_petroleros_utphnk/datapackage.json`).
