---
type: "Dataset"
title: "Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024"
description: "Porcentaje de la población que tiene acceso a fuentes mejoradas de agua."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8054470
      sha256: "0d6bb45a9c3cfdb053d522ce5907daed167440165271d9359ef0e70017669044"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26441977
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2059763
      sha256: "c670d70d16677daba0edc6861c34f52da98318f891f4975cab770db84d39ea46"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024

Porcentaje de la población que tiene acceso a fuentes mejoradas de agua.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_2d6e90006622`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de la Población con acceso a fuente de Agua mejorada según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_con_acceso_a_fuente_de_agua_mejorada_seg_n_municipio_2024/datapackage.json`).
