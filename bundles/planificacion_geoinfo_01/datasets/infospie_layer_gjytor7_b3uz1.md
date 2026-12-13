---
type: "Dataset"
title: "layer_gjytor7_b3uz1"
description: "Capa vectorial infospie:layer_gjytor7_b3uz1 de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/metadata.json"
    title: "Metadatos de infospie:layer_gjytor7_b3uz1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_gjytor7_b3uz1"
    alt_label:
      - "infospie:layer_gjytor7_b3uz1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6794338
      sha256: "30cad86d2db93dd3d0efda2da634c55b70bd675d2b4e45633261ae5fcae11ee5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21974600
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1308023
      sha256: "1db074f5e1a7ae72a570207e073b2bd0030b7bfed284e8081b5ee964203d2c83"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_gjytor7_b3uz1

Capa vectorial infospie:layer_gjytor7_b3uz1 de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_gjytor7_b3uz1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1)[^archive]
- **Fecha de archivado:** `2026-05-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 341
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_gjytor7_b3uz1`).
[^metadata]: Metadatos de infospie:layer_gjytor7_b3uz1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_gjytor7_b3uz1/datapackage.json`).
