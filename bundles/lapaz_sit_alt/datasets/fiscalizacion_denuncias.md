---
type: "Dataset"
title: "Denuncias"
description: "Denuncias para iniciar procesos de fiscalizacion"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/metadata.json"
    title: "Metadatos de fiscalizacion:denuncias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Denuncias"
    alt_label:
      - "fiscalizacion:denuncias"
      - "geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 236377
      sha256: "0c3fb12542bb1733694c7114248766ff1a73bbb0d95c26aef6a064ce077214e3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2600144
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120683
      sha256: "c33dbff8595e0b73f3e1f4c1e16e3f838ed68adc1eec7c0cfb0323c09d9ee323"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169167, -16.600052, -68.031976, -16.445409]
---

# Denuncias

Denuncias para iniciar procesos de fiscalizacion

## Ficha técnica

- **Capa original:** `fiscalizacion:denuncias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3033
- **Extensión WGS84:** `[-68.169167, -16.600052, -68.031976, -16.445409]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_denuncias`).
[^metadata]: Metadatos de fiscalizacion:denuncias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_denuncias/datapackage.json`).
