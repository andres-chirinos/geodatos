---
type: "Dataset"
title: "Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/metadata.json"
    title: "Metadatos de CENSO_2012_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012"
    alt_label:
      - "CENSO_2012_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012"
      - "geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8054976
      sha256: "a39269e84e6fadcd144b57876e724df6d494204b13276270660f6a0260142454"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26444413
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2027333
      sha256: "507768c61cd198d96b9117e9bb3c3e4ce8b6496ecdf220751983e23beaf58b41"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012

Expresa el incremento o disminución de personas por cada cien personas, durante el período intercensal.

## Ficha técnica

- **Capa original:** `CENSO_2012_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_ca8318fc3c5a`).
[^metadata]: Metadatos de CENSO_2012_E:Tasa Anual de Crecimiento Poblacional Intercensal según Municipio 2001 – 2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2012_e_tasa_anual_de_crecimiento_poblacional_intercensal_seg_n_municipio_2001_2012/datapackage.json`).
