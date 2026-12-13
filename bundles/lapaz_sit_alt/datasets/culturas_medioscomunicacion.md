---
type: "Dataset"
title: "Medios de comunicacion cultural"
description: "Mapa Cultural, Medios de comunicación, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/metadata.json"
    title: "Metadatos de culturas:mediosComunicacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Medios de comunicacion cultural"
    alt_label:
      - "culturas:mediosComunicacion"
      - "geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8482
      sha256: "ee585ba0d0a793e9b4515a265d8084cef236c875ca0ef756b706989b53869436"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25828
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20513
      sha256: "3748fe8e02f1c27f4bd623b98b0e6810b1bd46a27bd6ecb4899dc94abd85ef09"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.13754, -16.548492, -68.068232, -16.492742]
---

# Medios de comunicacion cultural

Mapa Cultural, Medios de comunicación, SMC

## Ficha técnica

- **Capa original:** `culturas:mediosComunicacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.13754, -16.548492, -68.068232, -16.492742]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_medioscomunicacion`).
[^metadata]: Metadatos de culturas:mediosComunicacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_medioscomunicacion/datapackage.json`).
