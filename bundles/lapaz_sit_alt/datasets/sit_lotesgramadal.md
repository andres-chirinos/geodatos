---
type: "Dataset"
title: "Lotes Gramadal"
description: "Capa Temporal"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/metadata.json"
    title: "Metadatos de sit:lotesgramadal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lotes Gramadal"
    alt_label:
      - "sit:lotesgramadal"
      - "geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10988
      sha256: "96829c936355c475b722b144443d4463eec425027c87fd1729edc3d597279054"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49646
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20346
      sha256: "d499dae305016c0f93b39a70a33170ba81ad7bee44cb2cbf81dfbb5ecfa4d52a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.098308, -16.55124, -68.094114, -16.546397]
---

# Lotes Gramadal

Capa Temporal

## Ficha técnica

- **Capa original:** `sit:lotesgramadal`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 227
- **Extensión WGS84:** `[-68.098308, -16.55124, -68.094114, -16.546397]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lotesgramadal`).
[^metadata]: Metadatos de sit:lotesgramadal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotesgramadal/datapackage.json`).
