---
type: "Dataset"
title: "Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024"
description: "Porcentaje de población que se autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano (NPIOCyA)."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8069586
      sha256: "5446f057b72ec54bc4e0a50661ae97b13d48c560dff228f22417b86ecb6987fc"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26651083
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1878198
      sha256: "92402c9dfaabda675030b8444a934d35b8c66355ecdfe566988be9950eaa6c1a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024

Porcentaje de población que se autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano (NPIOCyA).

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_c_fa52a46a7cd7`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de la Población que se Autoidentifica con alguna Nación Pueblo Indígena Originario Campesino y Afroboliviano según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_la_poblaci_n_que_se_autoidentifica_con_alguna_naci_n_pueblo_ind_gena_originario_campesino_y_afroboliviano_seg_n_municipio_2024/datapackage.json`).
