---
type: "Dataset"
title: "Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001"
description: "Porcentaje de hogares que tienen un cuarto exclusivo para cocinar."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/metadata.json"
    title: "Metadatos de CENSO_2001_E:Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001"
    alt_label:
      - "CENSO_2001_E:Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001"
      - "geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8049852
      sha256: "4cd27aa1ce2e3755b07481f70b8e21a6b8aa4ce7b70c2ef81520b1561381caae"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26412235
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1909536
      sha256: "c6d57ae9b9ac1fd15f5a56b471a6c97ab588740d50b35291206ab5de4fdce5e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001

Porcentaje de hogares que tienen un cuarto exclusivo para cocinar.

## Ficha técnica

- **Capa original:** `CENSO_2001_E:Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_c_45ab8e05b140`).
[^metadata]: Metadatos de CENSO_2001_E:Porcentaje de Hogares que tiene Cuarto solo para Cocinar según Municipio 2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2001_e_porcentaje_de_hogares_que_tiene_cuarto_solo_para_cocinar_seg_n_municipio_2001/datapackage.json`).
