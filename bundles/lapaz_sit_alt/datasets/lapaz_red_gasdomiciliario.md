---
type: "Dataset"
title: "Red de Gas domiciliario YPFB"
description: "Red de gas domiciliario - YPFB"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/metadata.json"
    title: "Metadatos de lapaz:red_gasdomiciliario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Gas domiciliario YPFB"
    alt_label:
      - "lapaz:red_gasdomiciliario"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1863140
      sha256: "b43f7ba50d234deb6322c5472d4c76563f01439e1bb45c22ac3b9a1623928289"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6719527
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 737940
      sha256: "c9ae86cb275bae304d2055349c97a92bf9f84b6ecbbded85d44b9a094a25d4d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171268, -16.602113, -68.025084, -16.436971]
---

# Red de Gas domiciliario YPFB

Red de gas domiciliario - YPFB

## Ficha técnica

- **Capa original:** `lapaz:red_gasdomiciliario`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20691
- **Extensión WGS84:** `[-68.171268, -16.602113, -68.025084, -16.436971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_gasdomiciliario`).
[^metadata]: Metadatos de lapaz:red_gasdomiciliario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_gasdomiciliario/datapackage.json`).
