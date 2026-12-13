---
type: "Dataset"
title: "Riesgos 2025"
description: "Riesgos 2025 optimizado para visualización"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/metadata.json"
    title: "Metadatos de sit:riesgo_riesgos2025opt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgos 2025"
    alt_label:
      - "sit:riesgo_riesgos2025opt"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21982421
      sha256: "30aac2ec832e263282066ed1da1a88485e19512c61d93e8d030053b2e9c4043b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97475888
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6007659
      sha256: "f8c48831abb100b67709a8ffaa134ef004f96f5a1b6049d45c034a664723ce48"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.172659, -16.616911, -67.971996, -16.387745]
---

# Riesgos 2025

Riesgos 2025 optimizado para visualización

## Ficha técnica

- **Capa original:** `sit:riesgo_riesgos2025opt`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 39159
- **Extensión WGS84:** `[-68.172659, -16.616911, -67.971996, -16.387745]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_riesgos2025opt`).
[^metadata]: Metadatos de sit:riesgo_riesgos2025opt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_riesgos2025opt/datapackage.json`).
