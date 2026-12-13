---
type: "Dataset"
title: "Drenaje Represas"
description: "Mapa de Drenaje del Área Urbana del Municipio de La Paz 2026, R.E. 0226/2026, SMRGV."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/metadata.json"
    title: "Metadatos de sit:drenaje_represas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Drenaje Represas"
    alt_label:
      - "sit:drenaje_represas"
      - "geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7810
      sha256: "56739a09d0aa3ebd59152506af45911b5c539642530551141f1b437c14e7ddea"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13402
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24237
      sha256: "2d1186d8713c4fd9c8e83b7839652155811c95fdc52936169d4b6294a5eb1269"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.122385, -16.41669, -67.993679, -16.326949]
---

# Drenaje Represas

Mapa de Drenaje del Área Urbana del Municipio de La Paz 2026, R.E. 0226/2026, SMRGV.

## Ficha técnica

- **Capa original:** `sit:drenaje_represas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.122385, -16.41669, -67.993679, -16.326949]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_drenaje_represas`).
[^metadata]: Metadatos de sit:drenaje_represas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_drenaje_represas/datapackage.json`).
