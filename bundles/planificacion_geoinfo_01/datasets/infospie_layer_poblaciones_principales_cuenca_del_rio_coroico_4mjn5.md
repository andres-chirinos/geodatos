---
type: "Dataset"
title: "Poblaciones Principales (Cuenca del Río Coroico)"
description: "El mapa muestra las poblaciones principales de los municipios involucrados en el análisis de riesgos, amenazas y vulnerabilidad al cambio climático en la cuenca del río Coroico para la propuesta de zonificación agroecológica de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/metadata.json"
    title: "Metadatos de infospie:layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Poblaciones Principales (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5363
      sha256: "52b241ad3d8fb8ba844b7e31faed875f02527888d75171840c9fd150bdbd20f8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11314
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21018
      sha256: "9425dffc19d95dd6753df90fd5966da714916b969228b5d450696e753c079213"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.10377, -16.380605, -67.524196, -15.324428]
---

# Poblaciones Principales (Cuenca del Río Coroico)

El mapa muestra las poblaciones principales de los municipios involucrados en el análisis de riesgos, amenazas y vulnerabilidad al cambio climático en la cuenca del río Coroico para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-68.10377, -16.380605, -67.524196, -15.324428]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_poblaciones_principales_cuenca_del_479cbdf98ed5`).
[^metadata]: Metadatos de infospie:layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_poblaciones_principales_cuenca_del_rio_coroico_4mjn5/datapackage.json`).
