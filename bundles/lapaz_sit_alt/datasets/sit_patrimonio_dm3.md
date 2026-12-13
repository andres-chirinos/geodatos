---
type: "Dataset"
title: "Patrimonio D.M. 3"
description: "Decreto Municipal 3, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/metadata.json"
    title: "Metadatos de sit:patrimonio_dm3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio D.M. 3"
    alt_label:
      - "sit:patrimonio_dm3"
      - "geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128586
      sha256: "01801b901108e0c8f33d3e7055277dd1c9d13bec942f5c8425341ac2b02adf09"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 679060
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63914
      sha256: "d78550b701fa86cfb6005699eee933645f1c23aa2b9892cc55abc5da18162358"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.14414, -16.541832, -68.077077, -16.48684]
---

# Patrimonio D.M. 3

Decreto Municipal 3, SMC

## Ficha técnica

- **Capa original:** `sit:patrimonio_dm3`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 689
- **Extensión WGS84:** `[-68.14414, -16.541832, -68.077077, -16.48684]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_dm3`).
[^metadata]: Metadatos de sit:patrimonio_dm3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_dm3/datapackage.json`).
