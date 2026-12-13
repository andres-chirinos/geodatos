---
type: "Dataset"
title: "Presencia de grava"
description: "El mapa presenta una representación geográfica de las áreas donde se encuentra presente este material granular en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/metadata.json"
    title: "Metadatos de infospie:layer_presencia_de_grava_ytynm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Presencia de grava"
    alt_label:
      - "infospie:layer_presencia_de_grava_ytynm"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10935307
      sha256: "5299ecb02f18b973d5ce930acdab795e5f131ae62f6a8330c12d57d1f2a641ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40400357
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6101673
      sha256: "14935b9ff86834abe3c39e9cca8bf0e948a2874fbd5c01258a6146344e2961ba"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644799, -22.904238, -57.454434, -9.673519]
---

# Presencia de grava

El mapa presenta una representación geográfica de las áreas donde se encuentra presente este material granular en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_presencia_de_grava_ytynm`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1949
- **Extensión WGS84:** `[-69.644799, -22.904238, -57.454434, -9.673519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_presencia_de_grava_ytynm`).
[^metadata]: Metadatos de infospie:layer_presencia_de_grava_ytynm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_presencia_de_grava_ytynm/datapackage.json`).
