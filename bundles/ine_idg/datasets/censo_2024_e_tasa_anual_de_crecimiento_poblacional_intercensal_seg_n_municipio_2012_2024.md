---
type: "Dataset"
title: "Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024"
description: "Expresa el incremento o disminución de personas por cada cien personas, durante el período intercensal."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024"
    alt_label:
      - "CENSO_2024_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8055435
      sha256: "4f34612e2a086a777c2911f8223d8ac62e92689cd39e28f37199dede1b1c1000"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26449976
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2052365
      sha256: "cf1e5903bea6e8e2521746864ac1073d69416faf48c6624ff89a5607843b1ebd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024

Expresa el incremento o disminución de personas por cada cien personas, durante el período intercensal.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_b23eb92f8b4c`).
[^metadata]: Metadatos de CENSO_2024_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2012 - 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2012_2024/datapackage.json`).
