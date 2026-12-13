---
type: "Dataset"
title: "Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024"
description: "Porcentaje de hogares que cuentan con vehículo automotor."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8048895
      sha256: "172b5df7ffe44ef9240f25e6b0c712757484c8c3e746771ddefe40a4bff8f1e6"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26407262
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1866703
      sha256: "123166d6b442f2aa1ee2e4f54ec86ab5460a45ff67ac1c34d6a0ab77e9f23230"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024

Porcentaje de hogares que cuentan con vehículo automotor.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_aut_d24321d5187d`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de Hogares con Tenencia de Vehículo Automotor según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_con_tenencia_de_veh_culo_automotor_seg_n_municipio_2024/datapackage.json`).
