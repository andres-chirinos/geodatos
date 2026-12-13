---
type: "Dataset"
title: "Patrimonio dibujo de lineas ó trazos"
description: "Patrimonio declarado Informe GAMLP SMCT DFPDCP UPAC No 937/2024"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/metadata.json"
    title: "Metadatos de patrimonio:patrimonio_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 305535
      sha256: "e4abc41a2ae06adfa203fcce2ba554b7ec40a9acb4b89023150e2601728b3eeb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2394900
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77550
      sha256: "33678d645c9da9b5cf6fecf792d98d684eee1d49864275df3eb4b5057c95f3aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153506, -16.508656, -68.117159, -16.495581]
---

# Patrimonio dibujo de lineas ó trazos

Patrimonio declarado Informe GAMLP SMCT DFPDCP UPAC No 937/2024

## Ficha técnica

- **Capa original:** `patrimonio:patrimonio_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5350
- **Extensión WGS84:** `[-68.153506, -16.508656, -68.117159, -16.495581]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_patrimonio_lineas`).
[^metadata]: Metadatos de patrimonio:patrimonio_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_patrimonio_lineas/datapackage.json`).
