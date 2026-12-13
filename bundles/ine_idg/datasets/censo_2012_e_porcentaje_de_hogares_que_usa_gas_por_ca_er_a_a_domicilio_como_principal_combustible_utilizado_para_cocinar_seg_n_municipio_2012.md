---
type: "Dataset"
title: "Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012"
description: "Porcentaje del tipo combustible gas por cañería (a domicilio) utilizado para cocinar en viviendas particulares, respecto del total de viviendas particulares con personas presentes. Clasifica a las viviendas según el combustible o la energía que se usa con mayor frecuencia para preparar o calentar l…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8054612
      sha256: "0e752f8dc2e4dcb9a4ae5818cecd3088678c4361e3ea2fd970d1b9a7e5c18ab1"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26457362
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2041386
      sha256: "0261ca746c7ffafc67adb647eb1c4718bd8b3a1b7c746c84b59674071353755c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012

Porcentaje del tipo combustible gas por cañería (a domicilio) utilizado para cocinar en viviendas particulares, respecto del total de viviendas particulares con personas presentes. Clasifica a las viviendas según el combustible o la energía que se usa con mayor frecuencia para preparar o calentar los alimentos, toma en cuenta: a) gas por cañería (a domicilio).

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_do_9e3d0c9fb2f0`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de hogares que usa Gas por Cañería (a Domicilio) como principal Combustible utilizado para Cocinar según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_hogares_que_usa_gas_por_ca_er_a_a_domicilio_como_principal_combustible_utilizado_para_cocinar_seg_n_municipio_2012/datapackage.json`).
