---
type: "Dataset"
title: "Pendiente Vias Catastro"
description: "Pendiente de Vias Catastro, SMM-DPVTA"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/metadata.json"
    title: "Metadatos de movilidad:viaspendiente en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pendiente Vias Catastro"
    alt_label:
      - "movilidad:viaspendiente"
      - "geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3055045
      sha256: "39448045b75d8d959cab797b052a3b2fd168b818a52bb39b407af54bca242b0f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13485759
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1470951
      sha256: "dabf071ea02a82ab80000a67ef58ce40961ed06d3615975164ef16d5d970d949"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171075, -16.608227, -68.016148, -16.425377]
---

# Pendiente Vias Catastro

Pendiente de Vias Catastro, SMM-DPVTA

## Ficha técnica

- **Capa original:** `movilidad:viaspendiente`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24590
- **Extensión WGS84:** `[-68.171075, -16.608227, -68.016148, -16.425377]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_viaspendiente`).
[^metadata]: Metadatos de movilidad:viaspendiente en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_viaspendiente/datapackage.json`).
