---
type: "Dataset"
title: "Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012"
description: "Porcentaje de población que habla al menos un idioma originario."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8063648
      sha256: "a4b1432bc9f07fd6e4a1a190837cd331547bbc913ccdc778bcd8d3d4378d7885"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26584163
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1880283
      sha256: "0c2628822cf9edf78b0282a0dc51e50145f8ee43a470ce2d77fbf9591bbb5b19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012

Porcentaje de población que habla al menos un idioma originario.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idio_7a82f5fb9bdf`).
[^metadata]: Metadatos de CENSO_2012_E:Porcentaje de Población que habla al menos un Idioma Originario según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_porcentaje_de_poblaci_n_que_habla_al_menos_un_idioma_originario_seg_n_municipio_2012/datapackage.json`).
