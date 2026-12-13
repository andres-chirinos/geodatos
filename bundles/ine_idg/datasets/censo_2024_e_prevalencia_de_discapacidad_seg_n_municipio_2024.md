---
type: "Dataset"
title: "Prevalencia de Discapacidad según Municipio 2024"
description: "Porcentaje de población de 5 o más años de edad con alguna dificultad permanente (mucha o total) en alguno de los cuatro dominios. Siguiendo los Principios y Recomendaciones para los Censo de Población y Vivienda Rev. 3 (Parte 4, Capítulo I, sección D, numeral 4.9) basados en el set corto de pregun…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Prevalencia de Discapacidad según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Prevalencia de Discapacidad según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Prevalencia de Discapacidad según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8047346
      sha256: "1e1ef422ed6faf9a39c87b48b441c1104d6df5b71218ee774828a3d70bf344f8"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26397031
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1859496
      sha256: "01b347b041130b898773a730a5632e410f157ceb792fdf7529d12ba890bd9f8f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Prevalencia de Discapacidad según Municipio 2024

Porcentaje de población de 5 o más años de edad con alguna dificultad permanente (mucha o total) en alguno de los cuatro dominios.

Siguiendo los Principios y Recomendaciones para los Censo de Población y Vivienda Rev. 3 (Parte 4, Capítulo I, sección D, numeral 4.9) basados en el set corto de preguntas del Grupo de Washington, recomiendan considerar cuatro dominios esenciales, para determinar la condición de discapacidad a partir de los datos del censo de una manera que permitiría la comparación internacional entre países.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Prevalencia de Discapacidad según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024`).
[^metadata]: Metadatos de CENSO_2024_E:Prevalencia de Discapacidad según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_prevalencia_de_discapacidad_seg_n_municipio_2024/datapackage.json`).
