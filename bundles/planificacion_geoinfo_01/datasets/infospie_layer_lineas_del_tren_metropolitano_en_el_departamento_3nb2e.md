---
type: "Dataset"
title: "Líneas del Tren Metropolitano en el Departamento de Cochabamba"
description: "El mapa muestra la clasificación de líneas del tren metropolitano en Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/metadata.json"
    title: "Metadatos de infospie:layer_lineas_del_tren_metropolitano_en_el_departamento__3nb2e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas del Tren Metropolitano en el Departamento de Cochabamba"
    alt_label:
      - "infospie:layer_lineas_del_tren_metropolitano_en_el_departamento__3nb2e"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3700
      sha256: "19b103a33c8a95f9a09c7960d502d9622ec115b49c7a7e696fe28f578cd444f6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1751
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20882
      sha256: "479a8875dfeadf00d5f95b2e367afa1b5141ac328201610027e8a980c32b9694"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.331492, -17.473113, -66.118479, -17.398642]
---

# Líneas del Tren Metropolitano en el Departamento de Cochabamba

El mapa muestra la clasificación de líneas del tren metropolitano en Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_lineas_del_tren_metropolitano_en_el_departamento__3nb2e`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.331492, -17.473113, -66.118479, -17.398642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_lineas_del_tren_metropolitano_en_e_9cfcd4dbdad0`).
[^metadata]: Metadatos de infospie:layer_lineas_del_tren_metropolitano_en_el_departamento__3nb2e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_lineas_del_tren_metropolitano_en_el_departamento_3nb2e/datapackage.json`).
