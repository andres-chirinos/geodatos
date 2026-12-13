---
type: "Dataset"
title: "Geología de Suelo del Municipio de Camiri - PTDI"
description: "El mapa presenta la distribución de unidades geológicas clasificadas por periodo en el municipio de Camiri, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/metadata.json"
    title: "Metadatos de infospie:layer_geologia_de_suelo_del_municipio_de_camiri__ptdi_mgvbu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geología de Suelo del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_geologia_de_suelo_del_municipio_de_camiri__ptdi_mgvbu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22592
      sha256: "6994ba99025455fcec2d8f6a92414748c9bf26af349197bb9834a1a5e4cc0ed3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57413
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62323
      sha256: "03e7880b40a13b9d73155b23811907e06a3cd41d1c32e7589b6465ed1e45126e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Geología de Suelo del Municipio de Camiri - PTDI

El mapa presenta la distribución de unidades geológicas clasificadas por periodo en el municipio de Camiri, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_geologia_de_suelo_del_municipio_de_camiri__ptdi_mgvbu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_de_suelo_del_municipio_de_270814e6d087`).
[^metadata]: Metadatos de infospie:layer_geologia_de_suelo_del_municipio_de_camiri__ptdi_mgvbu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_de_suelo_del_municipio_de_camiri_ptdi_mgvbu/datapackage.json`).
