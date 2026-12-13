---
type: "Dataset"
title: "Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024"
description: "Porcentaje de población que habla al menos un idiomas originario."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8063513
      sha256: "35779df81997a9af70266c10b8eb4e046f6335bef1f69f5212b0f4d0381a0662"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26574517
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1872155
      sha256: "9f82b3bce9838b4496894a3c22c9e7640cfb25d10b6648b097e92df986bed8b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024

Porcentaje de población que habla al menos un idiomas originario.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_f0a0efc05189`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2024/datapackage.json`).
