---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Presas Mi Agua FPS 2017"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de las Presas Mi Agua FPS 2017 en el marco del Plan Director de la Cuenca del Río Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/metadata.json"
    title: "Metadatos de geonode:azero_presas_miagua_fps_2017_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Presas Mi Agua FPS 2017"
    alt_label:
      - "geonode:azero_presas_miagua_fps_2017_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3353
      sha256: "7e55314da0319203763de39a4c32fb8e162ae2b85d5aac43d5200d0762cf3767"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1076
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18370
      sha256: "2f0df1b356a33e78f6e727db8c984add310f092b96bb3dceabc5b8cfae825902"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.423982, -19.433563, -64.35722, -19.375823]
---

# Plan Director Cuenca Río Azero - Presas Mi Agua FPS 2017

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de las Presas Mi Agua FPS 2017  en el marco del Plan Director de la Cuenca del Río Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_presas_miagua_fps_2017_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.423982, -19.433563, -64.35722, -19.375823]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miagua_fps_2017_1`).
[^metadata]: Metadatos de geonode:azero_presas_miagua_fps_2017_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miagua_fps_2017_1/datapackage.json`).
