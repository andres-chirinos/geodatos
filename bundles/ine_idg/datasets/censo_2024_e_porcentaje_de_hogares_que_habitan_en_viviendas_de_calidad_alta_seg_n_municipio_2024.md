---
type: "Dataset"
title: "Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024"
description: "Promedio de tres indicadores: indicador de calidad alta de la construcción, habitabilidad y servicios básicos."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8052533
      sha256: "a64de23c6f3316abd1a4f8a3d93c3e77ca051d301bcd1d9a84744ef2a5089362"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26430489
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2024341
      sha256: "dae1962c4543f7a10c8e1eaa2d110e8a47e44bfb3f7e764be360d42ce9bf122c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024

Promedio de tres indicadores: indicador de calidad alta de la construcción, habitabilidad y servicios básicos.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_4ebd4e143785`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de Hogares que habitan en Viviendas de Calidad Alta según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_habitan_en_viviendas_de_calidad_alta_seg_n_municipio_2024/datapackage.json`).
