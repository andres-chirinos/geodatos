---
type: "Dataset"
title: "Areas de Equipamiento"
description: "Areas de equipamiento general (historico)."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/metadata.json"
    title: "Metadatos de lapaz:areasequipamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas de Equipamiento"
    alt_label:
      - "lapaz:areasequipamiento"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1673519
      sha256: "66d761a2dca582ac1f8ed7276b2879cbc29b7800510dbde0999ab556a3a87053"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5715669
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 283617
      sha256: "0c3998e9268589d5ebf2f566485a987761436631019d8b30ded5bc4667c2a57b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.278256, -16.605813, -67.667517, -15.547812]
---

# Areas de Equipamiento

Areas de equipamiento general (historico).

## Ficha técnica

- **Capa original:** `lapaz:areasequipamiento`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6054
- **Extensión WGS84:** `[-68.278256, -16.605813, -67.667517, -15.547812]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_areasequipamiento`).
[^metadata]: Metadatos de lapaz:areasequipamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_areasequipamiento/datapackage.json`).
