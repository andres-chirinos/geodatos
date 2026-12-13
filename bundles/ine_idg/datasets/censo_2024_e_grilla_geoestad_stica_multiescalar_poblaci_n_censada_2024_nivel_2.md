---
type: "Dataset"
title: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2)"
description: "Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 2). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/metadata.json"
    title: "Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2)"
    alt_label:
      - "CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2)"
      - "geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3263240
      sha256: "a58d127bd30f6e115e8bed361f2e96abeeeb35548c4392c00ae5d141575b0a04"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9516552
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82965
      sha256: "c4e5601c0b6fc747b61f5d1ea372f557891f2f956a1bd4448765b7a799f66333"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.92175, -23.20085, -56.603322, -9.391548]
---

# Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2)

Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 2). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-69.92175, -23.20085, -56.603322, -9.391548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ba91804b7140`).
[^metadata]: Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 2) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_2/datapackage.json`).
