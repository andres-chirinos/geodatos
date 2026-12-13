---
type: "Dataset"
title: "Índice de Carga Económica según Municipio 2012"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Índice de Carga Económica según Municipio 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Carga Económica según Municipio 2012"
    alt_label:
      - "CENSO_2012_E:Índice de Carga Económica según Municipio 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050955
      sha256: "a51f5ba7a9d3a157cae0ae5b718c35b9de513e13242331a00f05074546514060"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26418703
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2043070
      sha256: "601df4b812a4145c7f0eaf9a540175ec477edac41492d40de9ffa1e5aa6d315d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Índice de Carga Económica según Municipio 2012

Cociente entre la Población Económicamente Inactiva (PEI) y la Población Económicamente Activa (PEA). Representa la carga económica que debe asimilar una persona económicamente activa en favor de una persona económicamente inactiva, es decir, la relación entre actividad y no actividad.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Índice de Carga Económica según Municipio 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012`).
[^metadata]: Metadatos de CENSO_2012_E:Índice de Carga Económica según Municipio 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_ndice_de_carga_econ_mica_seg_n_municipio_2012/datapackage.json`).
