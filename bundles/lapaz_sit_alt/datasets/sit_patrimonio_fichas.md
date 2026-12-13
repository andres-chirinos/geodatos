---
type: "Dataset"
title: "Patrimonio fichas SISPAC"
description: "Predios con Fichas SISPAC, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/metadata.json"
    title: "Metadatos de sit:patrimonio_fichas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio fichas SISPAC"
    alt_label:
      - "sit:patrimonio_fichas"
      - "geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 618092
      sha256: "eb6902961b0f84b6797990f1425f0dfe318a73510923596bc1e3d99fa03b8edc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3966555
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 164673
      sha256: "bed7ea644cd67c61d0bf5ed7a2a4958b4650f2814e58d05f524e95ff16e9eff0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167506, -16.541081, -68.086074, -16.460609]
---

# Patrimonio fichas SISPAC

Predios con Fichas SISPAC, SMC

## Ficha técnica

- **Capa original:** `sit:patrimonio_fichas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2706
- **Extensión WGS84:** `[-68.167506, -16.541081, -68.086074, -16.460609]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_fichas`).
[^metadata]: Metadatos de sit:patrimonio_fichas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_fichas/datapackage.json`).
