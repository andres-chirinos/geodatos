---
type: "Dataset"
title: "Movilidad cotidiana para Trabajar según Municipio 2024"
description: "Es la razón entre la población de trabajadores residentes habituales que trabajan en otro lugar geográfico del que residen y la población de trabajadores residentes habituales del lugar geográfico seleccionado."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Movilidad cotidiana para Trabajar según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Movilidad cotidiana para Trabajar según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Movilidad cotidiana para Trabajar según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8050902
      sha256: "b815419583207bcca0575a3ff497ef32f81f305e7eaea3eaf5e1ff56369eb859"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26420151
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2007597
      sha256: "f9af14dd9af522a6bcef3261b06dfcfbc3d86d457a287d6a64a49620d952ba6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Movilidad cotidiana para Trabajar según Municipio 2024

Es la razón entre la población de trabajadores residentes habituales que trabajan en otro lugar geográfico del que residen y la población de trabajadores residentes habituales del lugar geográfico seleccionado.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Movilidad cotidiana para Trabajar según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024`).
[^metadata]: Metadatos de CENSO_2024_E:Movilidad cotidiana para Trabajar según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json`).
