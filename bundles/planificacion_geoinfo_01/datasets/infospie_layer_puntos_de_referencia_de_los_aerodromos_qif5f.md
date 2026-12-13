---
type: "Dataset"
title: "Puntos de Referencia de los Aeródromos"
description: "El mapa muestra todos los puntos de referencia de los aeródromos distribuidos a nivel nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/metadata.json"
    title: "Metadatos de infospie:layer_puntos_de_referencia_de_los_aerodromos_qif5f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de Referencia de los Aeródromos"
    alt_label:
      - "infospie:layer_puntos_de_referencia_de_los_aerodromos_qif5f"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6762
      sha256: "7e565abe7fd504ccf65b095cf57634e6570fb42e74eb54252e75d1fc7e240f4d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15801
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21314
      sha256: "b403a14335994c3893183cbbf4062d0713f266099f0c2270ac599483c81d73cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.096483, -22.771816, -57.820119, -10.889017]
---

# Puntos de Referencia de los Aeródromos

El mapa muestra todos los puntos de referencia de los aeródromos distribuidos a nivel nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_puntos_de_referencia_de_los_aerodromos_qif5f`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-69.096483, -22.771816, -57.820119, -10.889017]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f`).
[^metadata]: Metadatos de infospie:layer_puntos_de_referencia_de_los_aerodromos_qif5f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_puntos_de_referencia_de_los_aerodromos_qif5f/datapackage.json`).
