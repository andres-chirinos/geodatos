---
type: "Dataset"
title: "Riesgos 2025"
description: "Riesgos 2025 optimizado para visualización"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/metadata.json"
    title: "Metadatos de sit:riesgo_riesgos2025opt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3693075
      sha256: "82350952a9ed8778c20908f18282594a5a505070471938a8e87f917728207e03"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11457973
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 841159
      sha256: "0f50166c2a8c2b1fb1ac9ae1d08352b86087a6aa629eacce258544bd96f12a5d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.172659, -16.584951, -67.972335, -16.394793]
---

# Riesgos 2025

Riesgos 2025 optimizado para visualización

## Ficha técnica

- **Capa original:** `sit:riesgo_riesgos2025opt`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.172659, -16.584951, -67.972335, -16.394793]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_riesgo_riesgos2025opt`).
[^metadata]: Metadatos de sit:riesgo_riesgos2025opt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_riesgo_riesgos2025opt/datapackage.json`).
