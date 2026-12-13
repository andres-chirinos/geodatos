---
type: "Dataset"
title: "Valoración Patrimonial"
description: "Valoración Patrimonial, DM 17 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/metadata.json"
    title: "Metadatos de patrimonio:valorPatrimonial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Valoración Patrimonial"
    alt_label:
      - "patrimonio:valorPatrimonial"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 113298
      sha256: "35132b610c38781b9101dd2688b13bc81b531f19f916f2535ddc3810585eabff"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 600727
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68372
      sha256: "e074f87fd8851f5e51ee66439faed851c14ebea6d5c6d05f440c5a5a17adb9a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153493, -16.541081, -68.086082, -16.353304]
---

# Valoración Patrimonial

Valoración Patrimonial, DM 17 2025.

## Ficha técnica

- **Capa original:** `patrimonio:valorPatrimonial`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 793
- **Extensión WGS84:** `[-68.153493, -16.541081, -68.086082, -16.353304]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_valorpatrimonial`).
[^metadata]: Metadatos de patrimonio:valorPatrimonial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_valorpatrimonial/datapackage.json`).
