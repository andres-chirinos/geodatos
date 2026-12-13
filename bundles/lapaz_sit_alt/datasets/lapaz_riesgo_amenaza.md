---
type: "Dataset"
title: "riesgo_amenaza"
description: "Capa vectorial lapaz:riesgo_amenaza de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/metadata.json"
    title: "Metadatos de lapaz:riesgo_amenaza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_amenaza"
    alt_label:
      - "lapaz:riesgo_amenaza"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2565421
      sha256: "06531dffe7cc0ff3e5ebf3d346c336328cb716d3de9dd5a8ea13deaae4e0bc2a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13664489
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2137246
      sha256: "45151d9c4df3d2cd3c26056e5e7b344fada71b5186c7dda9648d8a8a76271ed4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171056, -16.60434, -68.025181, -16.432304]
---

# riesgo_amenaza

Capa vectorial lapaz:riesgo_amenaza de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:riesgo_amenaza`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24302
- **Extensión WGS84:** `[-68.171056, -16.60434, -68.025181, -16.432304]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgo_amenaza`).
[^metadata]: Metadatos de lapaz:riesgo_amenaza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgo_amenaza/datapackage.json`).
