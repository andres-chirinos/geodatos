---
type: "Dataset"
title: "Arquitectura Moderna, siglo XX y contemporánea"
description: "Arquitectura Moderna, siglo XX y contemporánea con carácter patrimonial."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/metadata.json"
    title: "Metadatos de patrimonio:arquitectModerna en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Arquitectura Moderna, siglo XX y contemporánea"
    alt_label:
      - "patrimonio:arquitectModerna"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42806
      sha256: "6b9c57c24715aa363db4ec221949860848239b00dfbc8abba12bac472a4571e5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167143
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36148
      sha256: "8634fb4b5f59da84f2021e9dd6cd4f966886a8c74e2945c69b6fdf758800b273"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144367, -16.559749, -68.065193, -16.488906]
---

# Arquitectura Moderna, siglo XX y contemporánea

Arquitectura Moderna, siglo XX y contemporánea con carácter patrimonial.

## Ficha técnica

- **Capa original:** `patrimonio:arquitectModerna`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 131
- **Extensión WGS84:** `[-68.144367, -16.559749, -68.065193, -16.488906]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_arquitectmoderna`).
[^metadata]: Metadatos de patrimonio:arquitectModerna en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_arquitectmoderna/datapackage.json`).
