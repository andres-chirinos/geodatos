---
type: "Dataset"
title: "Red de Drenaje del Municipio de Montero - PTDI"
description: "El mapa muestra la red de drenaje del Municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/metadata.json"
    title: "Metadatos de infospie:layer_red_de_drenaje_del_municipio_de_montero__ptdi_8xo9uj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Drenaje del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_red_de_drenaje_del_municipio_de_montero__ptdi_8xo9uj"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65246
      sha256: "2689dad3dae482a0ce4767c950f613598d8e426d1ba0dac55d7dd548ad58ec06"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 170190
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54413
      sha256: "51df8a0a0da84b262d5d09c66528440f213b8f497a4db7d7a404bbd829e87238"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.33555, -17.426471, -63.128923, -17.25557]
---

# Red de Drenaje del Municipio de Montero - PTDI

El mapa muestra la red de drenaje del Municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_red_de_drenaje_del_municipio_de_montero__ptdi_8xo9uj`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-63.33555, -17.426471, -63.128923, -17.25557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_de_drenaje_del_municipio_de_mo_002813861d22`).
[^metadata]: Metadatos de infospie:layer_red_de_drenaje_del_municipio_de_montero__ptdi_8xo9uj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_de_drenaje_del_municipio_de_montero_ptdi_8xo9uj/datapackage.json`).
