---
type: "Dataset"
title: "Ductos"
description: "El mapa presenta las infraestructuras de transporte utilizadas para movilizar hidrocarburos, como gas natural y petróleo, desde los campos de producción hasta las plantas de procesamiento, los puntos de distribución y exportación, así como los consumidores finales en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/metadata.json"
    title: "Metadatos de infospie:layer_ductos_1z0yh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ductos"
    alt_label:
      - "infospie:layer_ductos_1z0yh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2179062
      sha256: "4230efcd6bf25fa100512f117ae6266922c41ee6a2839970f60dc48d7a924673"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8981592
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 127134
      sha256: "7c345f2ad3483933cc05b57c182080e494623af7ae2bb9a40e7e1b419fd12910"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.324384, -22.044626, -57.816934, -16.306835]
---

# Ductos

El mapa presenta las infraestructuras de transporte utilizadas para movilizar hidrocarburos, como gas natural y petróleo, desde los campos de producción hasta las plantas de procesamiento, los puntos de distribución y exportación, así como los consumidores finales en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_ductos_1z0yh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 457
- **Extensión WGS84:** `[-70.324384, -22.044626, -57.816934, -16.306835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_ductos_1z0yh`).
[^metadata]: Metadatos de infospie:layer_ductos_1z0yh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_ductos_1z0yh/datapackage.json`).
