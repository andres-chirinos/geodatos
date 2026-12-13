---
type: "Dataset"
title: "riesgo_area_urbana"
description: "Capa vectorial sit:riesgo_area_urbana de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/metadata.json"
    title: "Metadatos de sit:riesgo_area_urbana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_area_urbana"
    alt_label:
      - "sit:riesgo_area_urbana"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16492825
      sha256: "755dc735d98632ec247351ced7963b7b7221b45657121077f1397eaf9cb44c0a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 52914745
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2093387
      sha256: "98522363e772418ff4e62847bf5f41c32b54721948e3c2f87edd2385828a5f2f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171938, -16.608586, -67.938745, -16.281573]
---

# riesgo_area_urbana

Capa vectorial sit:riesgo_area_urbana de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:riesgo_area_urbana`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22857
- **Extensión WGS84:** `[-68.171938, -16.608586, -67.938745, -16.281573]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_area_urbana`).
[^metadata]: Metadatos de sit:riesgo_area_urbana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_area_urbana/datapackage.json`).
