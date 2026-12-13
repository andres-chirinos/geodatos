---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Presas Mi Riego FPS 2017"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de las Presas Mi Riego FPS 2017 en el marco del Plan Director de la Cuenca del Río Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/metadata.json"
    title: "Metadatos de geonode:azero_presas_miriego_fps_2017_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Presas Mi Riego FPS 2017"
    alt_label:
      - "geonode:azero_presas_miriego_fps_2017_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4085
      sha256: "2ccf1fc38ed2b30bd00410c244443648be85afc29b08714818841e0350e8c27e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3026
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21242
      sha256: "6b1de49b002d854e3094a0432ce49e68c16fdab7e7c92571ab56f627db9c76f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.482948, -19.91887, -64.283453, -19.241111]
---

# Plan Director Cuenca Río Azero - Presas Mi Riego FPS 2017

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de las Presas Mi Riego FPS 2017  en el marco del Plan Director de la Cuenca del Río Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_presas_miriego_fps_2017_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-64.482948, -19.91887, -64.283453, -19.241111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_presas_miriego_fps_2017_1`).
[^metadata]: Metadatos de geonode:azero_presas_miriego_fps_2017_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_presas_miriego_fps_2017_1/datapackage.json`).
