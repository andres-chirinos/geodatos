---
type: "Dataset"
title: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5)"
description: "Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 5). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/metadata.json"
    title: "Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5) en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5)"
    alt_label:
      - "CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5)"
      - "geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6362003
      sha256: "0d757d378e7b04ab0cca46b25d949a1262001d6d8dbbbfab1ae6d35bf5c5ec89"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66648318
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2245954
      sha256: "b6780866e149130ddfeea51cdd49943ac29efda8caee0561108aaec38815dc46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.675113, -22.898254, -57.425447, -9.675317]
---

# Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5)

Representa la concentración espacial de la población censada en Bolivia, utilizando una Grilla Geoestadística Multiescalar (Nivel 5). Esta herramienta permite un análisis geográfico estandarizado de los patrones de asentamiento a lo largo del territorio nacional.

## Ficha técnica

- **Capa original:** `CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5)`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0`](https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57861
- **Extensión WGS84:** `[-69.675113, -22.898254, -57.425447, -9.675317]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0) (`https://archive.org/details/geodatosbolivia_ine_idg_censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censa_ee852dbdfea0`).
[^metadata]: Metadatos de CENSO_2024_E:Grilla Geoestadística Multiescalar - Población Censada 2024 (Nivel 5) en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/censo_2024_e_grilla_geoestad_stica_multiescalar_poblaci_n_censada_2024_nivel_5/datapackage.json`).
