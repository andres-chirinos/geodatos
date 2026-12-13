---
type: "Dataset"
title: "Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024"
description: "Porcentaje del tipo combustible gas en garrafa utilizada para cocinar en viviendas particulares, respecto del total de viviendas particulares con personas presentes. Clasifica a las viviendas según el combustible o la energía que se usa con mayor frecuencia para preparar o calentar los alimentos, t…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8054704
      sha256: "6cb64bebc8e20e2e350b1af4654fb52ad15f52e0cbca2ccc76d0d6c96af9d5c1"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26452267
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024

Porcentaje del tipo combustible gas en garrafa utilizada para cocinar en viviendas particulares, respecto del total de viviendas particulares con personas presentes. Clasifica a las viviendas según el combustible o la energía que se usa con mayor frecuencia para preparar o calentar los alimentos, toma en cuenta: a) gas en garrafa.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_654e6b03a180`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de Hogares que usa Gas en Garrafa como principal Combustible utilizado para Cocinar según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_que_usa_gas_en_garrafa_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2024/datapackage.json`).
