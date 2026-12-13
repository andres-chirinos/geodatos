---
type: "Dataset"
title: "Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024"
description: "Porcentaje de hogares particulares por tenencia de bienes y servicios en Tecnologías de Información y Comunicación (TIC). Se entiende como hogar a la vivienda particular con personas presentes que tienen computadora, laptop o Tablet: Incluye la computadora de escritorio, la portátil (laptop o noteb…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8052494
      sha256: "9550ef66e705a4a3cbf98c4167d2177a61a73eb87b850bf09d8f8ce7ba27b99c"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26429223
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2025875
      sha256: "84286387dfda0d26457b9cd80ef40878ece18678408da7439bfd96d4e038285a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024

Porcentaje de hogares particulares por tenencia de bienes y servicios en Tecnologías de Información y Comunicación (TIC). Se entiende como hogar a la vivienda particular con personas presentes que tienen computadora, laptop o Tablet: Incluye la computadora de escritorio, la portátil (laptop o notebook); y también, la Tablet (computador de bolsillo). No incluye equipos con funciones de computador integradas, como los TV inteligentes y los dispositivos concebidos principalmente para telefonía, como los teléfonos inteligentes.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_lapto_df8cb15cbb73`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de Hogares que tienen Computadora Laptop o Tablet según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_tienen_computadora_laptop_o_tablet_seg_n_municipio_2024/datapackage.json`).
