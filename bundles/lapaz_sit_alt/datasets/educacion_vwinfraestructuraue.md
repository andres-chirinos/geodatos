---
type: "Dataset"
title: "vwInfraestructuraUE"
description: "Capa vectorial Educacion:vwInfraestructuraUE de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/metadata.json"
    title: "Metadatos de Educacion:vwInfraestructuraUE en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwInfraestructuraUE"
    alt_label:
      - "Educacion:vwInfraestructuraUE"
      - "geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 106431
      sha256: "94037d46f9f40016c9a11c0b6af2808dfa3600d7dfe2a7f43ad84e268c379b35"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2528204
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43356
      sha256: "90a9994288ae107518c81cb88356f5f396a3cd95bf693447b8d87c207592ae43"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167835, -16.58993, -67.667347, -15.666624]
---

# vwInfraestructuraUE

Capa vectorial Educacion:vwInfraestructuraUE de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Educacion:vwInfraestructuraUE`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 851
- **Extensión WGS84:** `[-68.167835, -16.58993, -67.667347, -15.666624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructuraue`).
[^metadata]: Metadatos de Educacion:vwInfraestructuraUE en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructuraue/datapackage.json`).
