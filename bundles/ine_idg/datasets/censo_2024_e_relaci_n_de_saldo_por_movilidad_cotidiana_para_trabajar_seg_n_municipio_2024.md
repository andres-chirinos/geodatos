---
type: "Dataset"
title: "Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024"
description: "Es la razón entre el saldo de movilidad y los residentes habituales de la ubicación geográfica seleccionada. Este representa la llegada o salida de ocupados al lugar, por cada 100 ocupados de 14 o más años de edad que son residentes habituales."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8052263
      sha256: "5a306304a6680d6ad460413f8811eb75147e6d9f63025a06f8ba11594eaee11d"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26427697
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024

Es la razón entre el saldo de movilidad y los residentes habituales de la ubicación geográfica seleccionada. Este representa la llegada o salida de ocupados al lugar, por cada 100 ocupados de 14 o más años de edad que son residentes habituales.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_tra_c8e206aaefff`).
[^metadata]: Metadatos de CENSO_2024_E:Relación de saldo por Movilidad cotidiana para Trabajar según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_relaci_n_de_saldo_por_movilidad_cotidiana_para_trabajar_seg_n_municipio_2024/datapackage.json`).
