---
type: "Dataset"
title: "Patrimonio dibujo de lineas ó trazos"
description: "Patrimonio declarado Informe GAMLP SMCT DFPDCP UPAC No 937/2024"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/metadata.json"
    title: "Metadatos de patrimonio:patrimonio_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio dibujo de lineas ó trazos"
    alt_label:
      - "patrimonio:patrimonio_lineas"
      - "geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 302153
      sha256: "f22bcf7627b8cc4276731256cb5f042c3e765a46b2fc1315bffb1d7d9a9e4f21"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2274205
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75710
      sha256: "fc58b2087feaa0cfa7c48b8d2d4cebc1b815f67f45264f47b7ceb9f5e360ac59"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153506, -16.508656, -68.117159, -16.495581]
---

# Patrimonio dibujo de lineas ó trazos

Patrimonio declarado Informe GAMLP SMCT DFPDCP UPAC No 937/2024

## Ficha técnica

- **Capa original:** `patrimonio:patrimonio_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.153506, -16.508656, -68.117159, -16.495581]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_patrimonio_patrimonio_lineas`).
[^metadata]: Metadatos de patrimonio:patrimonio_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/patrimonio_patrimonio_lineas/datapackage.json`).
