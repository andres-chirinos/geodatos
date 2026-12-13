---
type: "Dataset"
title: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4)"
description: "Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 4). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/metadata.json"
    title: "Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4)"
    alt_label:
      - "CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4)"
      - "geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3755878
      sha256: "bab23afa85512040f59f3a400bbf9c391816a2c60e137e61f06ef3bf3dcc0880"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18796440
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 635021
      sha256: "dca5df4e8a080d9657b91de04a882c4128dba4c961c4d9b3f84c6d84254f654c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.675113, -22.973967, -57.343234, -9.634793]
---

# Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4)

Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 4). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6607
- **Extensión WGS84:** `[-69.675113, -22.973967, -57.343234, -9.634793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_c07b17faae14`).
[^metadata]: Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 4) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_4/datapackage.json`).
