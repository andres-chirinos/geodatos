---
type: "Dataset"
title: "Índice de Carga Económica según Municipio 2024"
description: "Cociente entre la Población Económicamente Inactiva (PEI) y la Población Económicamente Activa (PEA). Representa la carga económica que debe asimilar una persona económicamente activa en favor de una persona económicamente inactiva, es decir, la relación entre actividad y no actividad."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Índice de Carga Económica según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Carga Económica según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Índice de Carga Económica según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050809
      sha256: "b8af3c2216eda0e2f09b054bde3a54cf752d607dd3f45e4bcb121794f46c291b"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26418715
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2040846
      sha256: "9b61b4d755b11137d5ee19eea3a5315cff9c5eda1fd27235d73dfac04fd61368"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Carga Económica según Municipio 2024

Cociente entre la Población Económicamente Inactiva (PEI) y la Población Económicamente Activa (PEA). Representa la carga económica que debe asimilar una persona económicamente activa en favor de una persona económicamente inactiva, es decir, la relación entre actividad y no actividad.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Índice de Carga Económica según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024`).
[^metadata]: Metadatos de CENSO_2024_E:Índice de Carga Económica según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_ndice_de_carga_econ_mica_seg_n_municipio_2024/datapackage.json`).
