---
type: "Dataset"
title: "Sumideros"
description: "Sumideros Dirección de Mantenimiento"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_sumideros"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_sumideros)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/metadata.json"
    title: "Metadatos de lapaz:sumideros en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sumideros"
    alt_label:
      - "lapaz:sumideros"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_sumideros"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_sumideros/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1282939
      sha256: "860fee1954964301c7b1a9ab063258c8dc64d4a10986ecf38ab664d439241956"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_sumideros/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18806758
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_sumideros/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 340821
      sha256: "e9bfb8be28175fd6782b5fb8b410f587f711dbe69e07cff1a9e87f9e02e36c87"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.365301, -16.600578, -68.023657, -16.136257]
---

# Sumideros

Sumideros Dirección de Mantenimiento

## Ficha técnica

- **Capa original:** `lapaz:sumideros`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_sumideros`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_sumideros)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18723
- **Extensión WGS84:** `[-68.365301, -16.600578, -68.023657, -16.136257]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_sumideros) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_sumideros`).
[^metadata]: Metadatos de lapaz:sumideros en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_sumideros/datapackage.json`).
