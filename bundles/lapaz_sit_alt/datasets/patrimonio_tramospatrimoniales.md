---
type: "Dataset"
title: "Tramos Patrimoniales"
description: "Tramos Patrimoniales, LM 17/2025."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/metadata.json"
    title: "Metadatos de patrimonio:tramosPatrimoniales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramos Patrimoniales"
    alt_label:
      - "patrimonio:tramosPatrimoniales"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8198
      sha256: "95975ad575d4e902f73989dd6e53e6e13dd0aefd275d1e2d57d2cebcb81ca97d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22232
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20024
      sha256: "ae3d103a451c0c9753fc9cf77a7258f7e985e524ea7ad33698b62ba921154d58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.142697, -16.529215, -68.107026, -16.49055]
---

# Tramos Patrimoniales

Tramos Patrimoniales, LM 17/2025.

## Ficha técnica

- **Capa original:** `patrimonio:tramosPatrimoniales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.142697, -16.529215, -68.107026, -16.49055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_tramospatrimoniales`).
[^metadata]: Metadatos de patrimonio:tramosPatrimoniales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_tramospatrimoniales/datapackage.json`).
