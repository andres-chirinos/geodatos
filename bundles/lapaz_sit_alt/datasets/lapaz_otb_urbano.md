---
type: "Dataset"
title: "OTBs urbanos"
description: "OTBs urbanos, fuente unidad de Limites DPOUT."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/metadata.json"
    title: "Metadatos de lapaz:otb_urbano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OTBs urbanos"
    alt_label:
      - "lapaz:otb_urbano"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 726243
      sha256: "f73b5ec3e9e1aa6b26cdb7d253a912835983aaea8773ea0356c8c107211c6b95"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2703056
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 282786
      sha256: "cbc4e7fa14b653e962734b31ba5f3f98030a3ca215cd48928b08739a8a2bfe99"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.609294, -68.01973, -16.42464]
---

# OTBs urbanos

OTBs urbanos, fuente unidad de Limites DPOUT.

## Ficha técnica

- **Capa original:** `lapaz:otb_urbano`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 643
- **Extensión WGS84:** `[-68.17166, -16.609294, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_urbano`).
[^metadata]: Metadatos de lapaz:otb_urbano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_urbano/datapackage.json`).
