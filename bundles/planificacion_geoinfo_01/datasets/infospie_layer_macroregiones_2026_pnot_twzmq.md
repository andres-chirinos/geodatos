---
type: "Dataset"
title: "Macroregiones 2026 - PNOT"
description: "El mapa muestra la delimitación de las macroregiones de Bolivia definidas en el marco del Plan Nacional de Ordenamiento Territorial (PNOT), identificando unidades territoriales con características biofísicas, ambientales, socioeconómicas y funcionales similares, como base para la planificación y ge…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/metadata.json"
    title: "Metadatos de infospie:layer_macroregiones_2026__pnot_twzmq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Macroregiones 2026 - PNOT"
    alt_label:
      - "infospie:layer_macroregiones_2026__pnot_twzmq"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8250011
      sha256: "7a57a7867aa5814befd07932c4ca558f9758500f3019c035e9147cf0d79c3aa5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27725479
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1959336
      sha256: "f1c8efe16559d7f60420b179675646615dc822c562d99ce25737cec2b0aa6859"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Macroregiones 2026 - PNOT

El mapa muestra la delimitación de las macroregiones de Bolivia definidas en el marco del Plan Nacional de Ordenamiento Territorial (PNOT), identificando unidades territoriales con características biofísicas, ambientales, socioeconómicas y funcionales similares, como base para la planificación y gestión integral del territorio.

## Ficha técnica

- **Capa original:** `infospie:layer_macroregiones_2026__pnot_twzmq`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq)[^archive]
- **Fecha de archivado:** `2026-06-03`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_macroregiones_2026_pnot_twzmq`).
[^metadata]: Metadatos de infospie:layer_macroregiones_2026__pnot_twzmq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_macroregiones_2026_pnot_twzmq/datapackage.json`).
