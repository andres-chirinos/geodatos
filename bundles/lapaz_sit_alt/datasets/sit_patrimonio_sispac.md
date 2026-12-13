---
type: "Dataset"
title: "Patrimonio SISPAC"
description: "Cruce de la tabla SISPAC y lotes catastro por medio del Código Catastral."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/metadata.json"
    title: "Metadatos de sit:patrimonio_sispac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Patrimonio SISPAC"
    alt_label:
      - "sit:patrimonio_sispac"
      - "geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 566097
      sha256: "87e7b4eb563b40498b840057072390b49274b23df9aa86b2efb1a400ea6ef72a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2675545
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 163769
      sha256: "bfca0a1025f026b19b84e069178539167ed5d8769fd7fb27ce202812ee8feb50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152822, -16.541081, -68.083542, -16.464931]
---

# Patrimonio SISPAC

Cruce de la tabla SISPAC y lotes catastro por medio del Código Catastral.

## Ficha técnica

- **Capa original:** `sit:patrimonio_sispac`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2933
- **Extensión WGS84:** `[-68.152822, -16.541081, -68.083542, -16.464931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_sispac`).
[^metadata]: Metadatos de sit:patrimonio_sispac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_sispac/datapackage.json`).
