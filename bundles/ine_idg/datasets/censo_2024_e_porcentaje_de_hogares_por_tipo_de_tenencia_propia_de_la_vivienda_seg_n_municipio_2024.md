---
type: "Dataset"
title: "Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024"
description: "Porcentaje de hogares que habitan en vivienda propia."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/metadata.json"
    title: "Metadatos de CENSO_2024_E:Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024"
    alt_label:
      - "CENSO_2024_E:Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024"
      - "geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8052539
      sha256: "27c7649e98bf46781661c573ca272399e97ab1dc7ba341aba3f0f450995f7f80"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26431175
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2024341
      sha256: "dae1962c4543f7a10c8e1eaa2d110e8a47e44bfb3f7e764be360d42ce9bf122c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024

Porcentaje de hogares que habitan en vivienda propia.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_68983a76ec40`).
[^metadata]: Metadatos de CENSO_2024_E:Porcentaje de hogares por tipo de tenencia propia de la vivienda según Municipio 2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_porcentaje_de_hogares_por_tipo_de_tenencia_propia_de_la_vivienda_seg_n_municipio_2024/datapackage.json`).
