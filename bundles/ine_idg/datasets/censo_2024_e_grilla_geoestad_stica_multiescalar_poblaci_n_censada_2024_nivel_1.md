---
type: "Dataset"
title: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1)"
description: "Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 1). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/metadata.json"
    title: "Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1)"
    alt_label:
      - "CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1)"
      - "geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3274666
      sha256: "3b92c4abc752fb5a177ed9fcfdf6a55bd145babba4c36613e9eb43bbf09ab264"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9419450
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63032
      sha256: "5badb634e09eba8796afc4af9580d694632c835b7f3d1ee33af091a9267147a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.92175, -24.217028, -56.603322, -8.294889]
---

# Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1)

Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 1). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-69.92175, -24.217028, -56.603322, -8.294889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_4bca001cff6f`).
[^metadata]: Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 1) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_1/datapackage.json`).
