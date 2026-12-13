---
type: "Dataset"
title: "vwLevProgramacion"
description: "Capa vectorial levantamiento:LevantamientoProgramacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/metadata.json"
    title: "Metadatos de levantamiento:LevantamientoProgramacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwLevProgramacion"
    alt_label:
      - "levantamiento:LevantamientoProgramacion"
      - "geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1445800
      sha256: "f44154a0ecc4f390586c36d174194b6f8cf9e3ebd49205f3574e1a1d6fe5b003"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17038839
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 696003
      sha256: "39d3f6cfcb0a2500490e5932830bcf329a89cb1b5830a6ab3e13d8df861d1319"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170855, -16.600288, -68.011836, -16.429044]
---

# vwLevProgramacion

Capa vectorial levantamiento:LevantamientoProgramacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:LevantamientoProgramacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 51704
- **Extensión WGS84:** `[-68.170855, -16.600288, -68.011836, -16.429044]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientoprogramacion`).
[^metadata]: Metadatos de levantamiento:LevantamientoProgramacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientoprogramacion/datapackage.json`).
