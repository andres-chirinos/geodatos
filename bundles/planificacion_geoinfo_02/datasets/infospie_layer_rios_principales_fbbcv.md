---
type: "Dataset"
title: "Ríos principales"
description: "El mapa muestra la distribución de los ríos principales existentes en territorio nacional. La información fue producida por el Servicio Nacional de Hidrografia Naval."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/metadata.json"
    title: "Metadatos de infospie:layer_rios_principales_fbbcv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos principales"
    alt_label:
      - "infospie:layer_rios_principales_fbbcv"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24868999
      sha256: "96525ce65e79b8b8448079bdf368a9f768e85599d1859a4015227ba0383ad45d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62306876
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1916382
      sha256: "a249626bf8f5615ec9d02b1cac83f231d7f10dc1873a6183f4564d3a7155e8b9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572442, -22.917637, -58.117274, -9.654146]
---

# Ríos principales

El mapa muestra la distribución de los ríos principales existentes en territorio nacional. La información fue producida por el Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `infospie:layer_rios_principales_fbbcv`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 291
- **Extensión WGS84:** `[-69.572442, -22.917637, -58.117274, -9.654146]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rios_principales_fbbcv`).
[^metadata]: Metadatos de infospie:layer_rios_principales_fbbcv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rios_principales_fbbcv/datapackage.json`).
