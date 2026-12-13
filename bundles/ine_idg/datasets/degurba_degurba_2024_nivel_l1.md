---
type: "Dataset"
title: "DEGURBA 2024 Nivel L1"
description: "La metodología DEGURBA (Degree of Urbanisation / Grado de Urbanización) es un estándar internacional que clasifica todo el territorio en categorías de urbanización utilizando la densidad de población como criterio principal, aplicado sobre una grilla geo-estadística uniforme (celdas de 1 km2). El N…"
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
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/metadata.json"
    title: "Metadatos de DEGURBA:DEGURBA 2024 Nivel L1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "DEGURBA 2024 Nivel L1"
    alt_label:
      - "DEGURBA:DEGURBA 2024 Nivel L1"
      - "geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1080546
      sha256: "c6bdaba38b95fedcbeffa212d15d79760577c25f8ef5a7c092d9a886fe57285f"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2506168
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106901
      sha256: "18486528d23454797e210fa96abe62bb5f18c1c247edcaf452f084d7cda7f627"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# DEGURBA 2024 Nivel L1

La metodología DEGURBA (Degree of Urbanisation / Grado de Urbanización) es un estándar internacional que clasifica todo el territorio en categorías de urbanización utilizando la densidad de población como criterio principal, aplicado sobre una grilla geo-estadística uniforme (celdas de 1 km2).
El Nivel L1 es la clasificación fundamental de DEGURBA, dividiendo las áreas en tres categorías principales según el cumplimiento umbrales: Periurbano, Urbano y Rural. Según datos CNPV 2024.

## Ficha técnica

- **Capa original:** `DEGURBA:DEGURBA 2024 Nivel L1`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1`](https://archive.org/details/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 291
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1) (`https://archive.org/details/geodatosbolivia_ine_idg_degurba_degurba_2024_nivel_l1`).
[^metadata]: Metadatos de DEGURBA:DEGURBA 2024 Nivel L1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/degurba_degurba_2024_nivel_l1/datapackage.json`).
