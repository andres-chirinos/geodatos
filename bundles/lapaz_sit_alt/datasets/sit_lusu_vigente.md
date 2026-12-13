---
type: "Dataset"
title: "LUSU Patrones"
description: "Patrones de asentamiento vigente Ley de Uso Urbano del Suelo."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/metadata.json"
    title: "Metadatos de sit:lusu_vigente en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUSU Patrones"
    alt_label:
      - "sit:lusu_vigente"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14028811
      sha256: "262bb8a779f14955082f4947ca37fffcab98106a71f77cca0b364e2e697fd050"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 91561019
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4767878
      sha256: "710c805028782b85ae1375a06bdc67bda569d574284a3430b9c1c3b628861aad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171626, -16.608977, -68.01973, -16.42464]
---

# LUSU Patrones

Patrones de asentamiento vigente Ley de Uso Urbano del Suelo.

## Ficha técnica

- **Capa original:** `sit:lusu_vigente`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.171626, -16.608977, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_vigente`).
[^metadata]: Metadatos de sit:lusu_vigente en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_vigente/datapackage.json`).
