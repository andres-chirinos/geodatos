---
type: "Dataset"
title: "Patrimonio Arqueológico Subsuelo"
description: "Capa vectorial sit:lusu_arqueologico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/metadata.json"
    title: "Metadatos de sit:lusu_arqueologico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio Arqueológico Subsuelo"
    alt_label:
      - "sit:lusu_arqueologico"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80864
      sha256: "92f2175f102ba5d57a570d9ccd900f961d119b704d7c4f72701f3edfbd3244e4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 279651
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59845
      sha256: "115393e04f2304a3b42c1b52934e0a925ac395c394c41d130051e9a98885948a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152945, -16.569989, -68.024704, -16.43322]
---

# Patrimonio Arqueológico Subsuelo

Capa vectorial sit:lusu_arqueologico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:lusu_arqueologico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-68.152945, -16.569989, -68.024704, -16.43322]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_arqueologico`).
[^metadata]: Metadatos de sit:lusu_arqueologico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_arqueologico/datapackage.json`).
