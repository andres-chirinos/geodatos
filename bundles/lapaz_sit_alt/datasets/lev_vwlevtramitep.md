---
type: "Dataset"
title: "vwlevtramitep"
description: "Capa vectorial lev:vwlevtramitep de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/metadata.json"
    title: "Metadatos de lev:vwlevtramitep en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwlevtramitep"
    alt_label:
      - "lev:vwlevtramitep"
      - "geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2939035
      sha256: "8a8cd06708323cfc1a174a29907846099db5957da047e44c8389b148d5b51c6b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23651947
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93236
      sha256: "f6b9a2db0b9e3ee4aa70f3e0478907b695c81a0dbac6c31be3a086546d32aa4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-159.232125, -85.527004, -68.011204, -16.418712]
---

# vwlevtramitep

Capa vectorial lev:vwlevtramitep de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:vwlevtramitep`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 28908
- **Extensión WGS84:** `[-159.232125, -85.527004, -68.011204, -16.418712]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_vwlevtramitep`).
[^metadata]: Metadatos de lev:vwlevtramitep en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_vwlevtramitep/datapackage.json`).
