---
type: "Dataset"
title: "Organizaciones Territorial de Base - Atlas"
description: "Atlas Socio demografico"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/metadata.json"
    title: "Metadatos de lapaz:otb_atlas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territorial de Base - Atlas"
    alt_label:
      - "lapaz:otb_atlas"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 258581
      sha256: "49c33cd0ae6fc1ee15d473b3cb38f34fa77d0a8b1df3dfeefe715a63dbb1effa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 973558
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 143483
      sha256: "30efd05c1b191e44f2752edee21f5f20e095f955712eb69f5e53e89247ad6ce2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171687, -16.613707, -68.018232, -16.429201]
---

# Organizaciones Territorial de Base - Atlas

Atlas Socio demografico

## Ficha técnica

- **Capa original:** `lapaz:otb_atlas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 546
- **Extensión WGS84:** `[-68.171687, -16.613707, -68.018232, -16.429201]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_atlas`).
[^metadata]: Metadatos de lapaz:otb_atlas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_atlas/datapackage.json`).
