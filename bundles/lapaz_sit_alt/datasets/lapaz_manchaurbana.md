---
type: "Dataset"
title: "Crecimiento de la Mancha Urbana"
description: "Capa vectorial lapaz:manchaurbana de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/metadata.json"
    title: "Metadatos de lapaz:manchaurbana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Crecimiento de la Mancha Urbana"
    alt_label:
      - "lapaz:manchaurbana"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13215595
      sha256: "2d9943f8bc9e91471c4a8abb5ddf6cba5929dfc1428eb33e71f39d1fec19ba69"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31362190
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 405366
      sha256: "85cabe89abc3931750fc0f1ca03e49f89cef98b55d4a1c75afd1613f5e0bc9e8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171599, -16.616606, -67.641684, -15.510232]
---

# Crecimiento de la Mancha Urbana

Capa vectorial lapaz:manchaurbana de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:manchaurbana`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.171599, -16.616606, -67.641684, -15.510232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_manchaurbana`).
[^metadata]: Metadatos de lapaz:manchaurbana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_manchaurbana/datapackage.json`).
