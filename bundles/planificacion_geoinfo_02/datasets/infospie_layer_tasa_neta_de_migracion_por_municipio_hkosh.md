---
type: "Dataset"
title: "Tasa neta de migración por municipio"
description: "El mapa muestra la tasa neta de migración por municipio en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/metadata.json"
    title: "Metadatos de infospie:layer_tasa_neta_de_migracion_por_municipio_hkosh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa neta de migración por municipio"
    alt_label:
      - "infospie:layer_tasa_neta_de_migracion_por_municipio_hkosh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14455979
      sha256: "eafd417b19ee0b01044010cf0674e2d776e3e7ed4e88fb476ff48875a15288fc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51472995
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3666770
      sha256: "2c926dcfb39522f3894f787498f160b379618f250054266edf2cc0b09c94bea8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Tasa neta de migración por municipio

El mapa muestra la tasa neta de migración por municipio en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_tasa_neta_de_migracion_por_municipio_hkosh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2118
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh`).
[^metadata]: Metadatos de infospie:layer_tasa_neta_de_migracion_por_municipio_hkosh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_neta_de_migracion_por_municipio_hkosh/datapackage.json`).
