---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Estaciones Meteorologicas"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante des las estaciones meteorologicas, en el marco del Plan Director de la Cuenca del Lago Poopó."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/metadata.json"
    title: "Metadatos de geonode:est_meteorologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Estaciones Meteorologicas"
    alt_label:
      - "geonode:est_meteorologicas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25188
      sha256: "cf740d58802670de99c6e350a4b0449d377004743549f95c674fb39901f99719"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49777
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28220
      sha256: "103f57f63e19375c58542a6608bfbc1befa3147ca91134587106da433b55cb7d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.704167, -20.45, -65.337778, -16.882778]
---

# Plan Director Cuenca Lago Poopó - Estaciones Meteorologicas

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante des las estaciones meteorologicas, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:est_meteorologicas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-68.704167, -20.45, -65.337778, -16.882778]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_est_meteorologicas`).
[^metadata]: Metadatos de geonode:est_meteorologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_est_meteorologicas/datapackage.json`).
