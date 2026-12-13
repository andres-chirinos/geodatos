---
type: "Dataset"
title: "Red Hídrica (Cuenca del Río Coroico)"
description: "El mapa muestra la red hídrica generada a partir del análisis de riesgos, amenazas y vulnerabilidad al cambio climático en la cuenca del Río Coroico, para la propuesta de zonificación agroecológica de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/metadata.json"
    title: "Metadatos de infospie:layer_red_hidrica_cuenca_del_rio_coico_skvby en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Hídrica (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_red_hidrica_cuenca_del_rio_coico_skvby"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 541505
      sha256: "a13af2b1b631bced08c040a50ac1f6891d92ec045539f6152e12d9200437c08d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1576010
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 207180
      sha256: "255ccb1e853c5cb3e34f6d4a66063344f4484b41661eceb4060517c7c4120103"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.531455, -16.401866, -67.235863, -15.100761]
---

# Red Hídrica (Cuenca del Río Coroico)

El mapa muestra la red hídrica generada a partir del análisis de riesgos, amenazas y vulnerabilidad al cambio climático en la cuenca del Río Coroico, para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_red_hidrica_cuenca_del_rio_coico_skvby`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2116
- **Extensión WGS84:** `[-68.531455, -16.401866, -67.235863, -15.100761]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby`).
[^metadata]: Metadatos de infospie:layer_red_hidrica_cuenca_del_rio_coico_skvby en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_hidrica_cuenca_del_rio_coico_skvby/datapackage.json`).
