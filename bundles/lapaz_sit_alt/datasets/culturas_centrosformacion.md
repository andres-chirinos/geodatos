---
type: "Dataset"
title: "Centros de Formación"
description: "Mapa Cultural, centros de formación y capacitación artística, SMC."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/metadata.json"
    title: "Metadatos de culturas:centrosFormacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Formación"
    alt_label:
      - "culturas:centrosFormacion"
      - "geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34788
      sha256: "23646886b44a4e8fb60d4294b72529d2f1b7b08e549dbeea79b5ef092bacac05"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 125837
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25055
      sha256: "ed13a1deaa84627e5255fb0f50724257d46277bedea29905edfc79f99aa54d1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167843, -16.569746, -68.049453, -16.474309]
---

# Centros de Formación

Mapa Cultural, centros de formación y capacitación artística, SMC.

## Ficha técnica

- **Capa original:** `culturas:centrosFormacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 117
- **Extensión WGS84:** `[-68.167843, -16.569746, -68.049453, -16.474309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_centrosformacion`).
[^metadata]: Metadatos de culturas:centrosFormacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_centrosformacion/datapackage.json`).
