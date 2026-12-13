---
type: "Dataset"
title: "Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024"
description: "Porcentaje de personas que se encuentran registradas en la oficialía de identificación y cuentan con cedula de identidad boliviana o cedula boliviana de extranjero."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050447
      sha256: "c376426998a16b7a46a13ad4eb2cf7e4d3708fb6465a8a542dada84f707cec50"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26430237
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1928317
      sha256: "3a014d1416291e61385be1d81df1bf903139da81f5643508679a10580e2e8b8d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024

Porcentaje de personas que se encuentran registradas en la oficialía de identificación y cuentan con cedula de identidad boliviana o cedula boliviana de extranjero.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_ante_112c2c81f507`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de Población con Tenencia Actual o Anterior de la Cédula de Identidad Boliviana según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_con_tenencia_actual_o_anterior_de_la_c_dula_de_identidad_boliviana_seg_n_municipio_2024/datapackage.json`).
