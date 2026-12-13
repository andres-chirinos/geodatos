---
type: "Dataset"
title: "Cuenca del Río Coroico"
description: "El mapa muestra la cuenca del río Coroico, empleada en el análisis de riesgos, amenazas y vulnerabilidad frente al cambio climático para la propuesta de zonificación agroecológica de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/metadata.json"
    title: "Metadatos de infospie:layer_cuenca_del_rio_coroico_ht22v en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca del Río Coroico"
    alt_label:
      - "infospie:layer_cuenca_del_rio_coroico_ht22v"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 457697
      sha256: "3f2b28ea61e1adcf3adde31353a479d4aeb38e69205bce814143d641bec43432"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 995793
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 96889
      sha256: "fff62f757e22ad96ff02c90adf2379d3ced9a0f55d934e5277f2b0fc54b250c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.247739, -16.332429, -67.279221, -15.499937]
---

# Cuenca del Río Coroico

El mapa muestra la cuenca del río Coroico, empleada en el análisis de riesgos, amenazas y vulnerabilidad frente al cambio climático para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_cuenca_del_rio_coroico_ht22v`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.247739, -16.332429, -67.279221, -15.499937]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cuenca_del_rio_coroico_ht22v`).
[^metadata]: Metadatos de infospie:layer_cuenca_del_rio_coroico_ht22v en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cuenca_del_rio_coroico_ht22v/datapackage.json`).
