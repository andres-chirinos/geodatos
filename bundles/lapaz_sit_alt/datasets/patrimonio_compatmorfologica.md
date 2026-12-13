---
type: "Dataset"
title: "Compatibilidad Morfológica"
description: "Compatibilidad Morfologica, DM 117/2025"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/metadata.json"
    title: "Metadatos de patrimonio:compatMorfologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Compatibilidad Morfológica"
    alt_label:
      - "patrimonio:compatMorfologica"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64935
      sha256: "d3bafda3e9a6771fdca82a19d21a111ae26d7b2af5887de29693f7c77c8acfee"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 307983
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45935
      sha256: "0004db75bf58989b372aee7b2c435871045690ae08ba22d82e49df379c58b35e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.141818, -16.529053, -68.105459, -16.488403]
---

# Compatibilidad Morfológica

Compatibilidad Morfologica, DM 117/2025

## Ficha técnica

- **Capa original:** `patrimonio:compatMorfologica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 518
- **Extensión WGS84:** `[-68.141818, -16.529053, -68.105459, -16.488403]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_compatmorfologica`).
[^metadata]: Metadatos de patrimonio:compatMorfologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_compatmorfologica/datapackage.json`).
