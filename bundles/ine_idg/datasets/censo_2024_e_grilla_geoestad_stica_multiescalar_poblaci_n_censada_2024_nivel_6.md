---
type: "Dataset"
title: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6)"
description: "Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 6). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/metadata.json"
    title: "Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6)"
    alt_label:
      - "CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6)"
      - "geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28180955
      sha256: "b688e3c8fb77ab2c3c4ecf3a830d27f8a36d5863bb3be11d3041d1a4270e8216"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 529189584
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22752694
      sha256: "0fc6589b5a149b8875af1c4e2897639c7cef4edad9be4013418f1a4c02c4d7d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.647709, -22.898254, -57.452851, -9.66181]
---

# Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6)

Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 6). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 515390
- **Extensión WGS84:** `[-69.647709, -22.898254, -57.452851, -9.66181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_895c163e1114`).
[^metadata]: Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 6) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_6/datapackage.json`).
