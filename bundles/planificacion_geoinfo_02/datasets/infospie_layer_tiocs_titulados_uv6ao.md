---
type: "Dataset"
title: "TIOCs Titulados"
description: "El mapa presenta información gráfica de predios titulados a nivel nacional por su clasificación, dentro las TIOC"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/metadata.json"
    title: "Metadatos de infospie:layer_tiocs_titulados_uv6ao en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TIOCs Titulados"
    alt_label:
      - "infospie:layer_tiocs_titulados_uv6ao"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 116107049
      sha256: "f2f37e610b958748ae505b484f5479b420bb2e3ae2dece0d26cd82c166f23030"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 300424309
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5922805
      sha256: "5a74d7a6f7937fe1134b372b7e10f2be486329b852a0f10bfe19c992d8fde9f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.494027, -22.905584, -57.713896, -10.900933]
---

# TIOCs Titulados

El mapa presenta información gráfica de predios titulados a nivel nacional por su clasificación, dentro las TIOC

## Ficha técnica

- **Capa original:** `infospie:layer_tiocs_titulados_uv6ao`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1454
- **Extensión WGS84:** `[-69.494027, -22.905584, -57.713896, -10.900933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tiocs_titulados_uv6ao`).
[^metadata]: Metadatos de infospie:layer_tiocs_titulados_uv6ao en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tiocs_titulados_uv6ao/datapackage.json`).
