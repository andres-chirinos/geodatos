---
type: "Dataset"
title: "Establecimientos de salud (2023)"
description: "El mapa presenta la distribución de las diferentes categorías de establecimientos de salud en todo el Estado Plurinacional de Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/metadata.json"
    title: "Metadatos de infospie:layer_establecimientos_de_salud_2023_25xbn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de salud (2023)"
    alt_label:
      - "infospie:layer_establecimientos_de_salud_2023_25xbn"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 238033
      sha256: "a477fcc741b19f3d78dd17b05ddff22d107d2f24706c1a0b51605115a38882d2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1870983
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124738
      sha256: "9dd4b76573f2743d98b544599dc42100dbe0d606dec5cc48e201805a083d5567"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564326, -22.851448, -57.712307, -9.704484]
---

# Establecimientos de salud (2023)

El mapa presenta la distribución de las diferentes categorías de establecimientos de salud en todo el Estado Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_establecimientos_de_salud_2023_25xbn`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.564326, -22.851448, -57.712307, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_establecimientos_de_salud_2023_25xbn`).
[^metadata]: Metadatos de infospie:layer_establecimientos_de_salud_2023_25xbn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_establecimientos_de_salud_2023_25xbn/datapackage.json`).
