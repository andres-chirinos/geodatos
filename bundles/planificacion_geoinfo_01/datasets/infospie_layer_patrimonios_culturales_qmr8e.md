---
type: "Dataset"
title: "Patrimonios culturales"
description: "El mapa presenta la ubicación de los patrimonios culturales a nivel nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/metadata.json"
    title: "Metadatos de infospie:layer_patrimonios_culturales_qmr8e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonios culturales"
    alt_label:
      - "infospie:layer_patrimonios_culturales_qmr8e"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10640
      sha256: "fc651daf22201173eed41969ed5acda2aa42007329c76f525c40cba820c86925"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37451
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28068
      sha256: "606453b463af07b1396e47b5e1ce5a96ee70f95aa0ffc90d17d4bb5903f74ac3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.193204, -22.792008, -60.029583, -11.017931]
---

# Patrimonios culturales

El mapa presenta la ubicación de los patrimonios culturales a nivel nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_patrimonios_culturales_qmr8e`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 123
- **Extensión WGS84:** `[-69.193204, -22.792008, -60.029583, -11.017931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_patrimonios_culturales_qmr8e`).
[^metadata]: Metadatos de infospie:layer_patrimonios_culturales_qmr8e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_patrimonios_culturales_qmr8e/datapackage.json`).
