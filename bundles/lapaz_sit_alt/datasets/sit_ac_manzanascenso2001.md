---
type: "Dataset"
title: "Manzanas Censo 2001"
description: "Manzanas con datos del Censo 2001"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/metadata.json"
    title: "Metadatos de sit:ac_manzanascenso2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Manzanas Censo 2001"
    alt_label:
      - "sit:ac_manzanascenso2001"
      - "geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7324423
      sha256: "f87ea0353f1d5017f3fcb4215ab84afeaf41f7618a2044f06981deef59b0b616"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21924181
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1136089
      sha256: "3c228394599fc56d7079ddeb25e26e5e1947564c91d708c4b42347d6f716ea0c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.603663, -68.024093, -16.387568]
---

# Manzanas Censo 2001

Manzanas con datos del Censo 2001

## Ficha técnica

- **Capa original:** `sit:ac_manzanascenso2001`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 7928
- **Extensión WGS84:** `[-68.170934, -16.603663, -68.024093, -16.387568]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_manzanascenso2001`).
[^metadata]: Metadatos de sit:ac_manzanascenso2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_manzanascenso2001/datapackage.json`).
