---
type: "Dataset"
title: "Estructura vial"
description: "Estructura y registro vial de la ciudad de La Paz"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/metadata.json"
    title: "Metadatos de sit:vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estructura vial"
    alt_label:
      - "sit:vias"
      - "geodatosbolivia_lapaz_sit_sit_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 492081
      sha256: "83c0aa70e7728f16824ab43ab4895e43288dd8ebe4376349c53f33b1a68dbd7e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3537749
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 205913
      sha256: "39a5325438ac90f588a9963fc5eabd72a5127bdf633436c458c6d1fc8a241a17"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171009, -16.601067, -68.028751, -16.428911]
---

# Estructura vial

Estructura y registro vial de la ciudad de La Paz

## Ficha técnica

- **Capa original:** `sit:vias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_vias`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_vias)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.171009, -16.601067, -68.028751, -16.428911]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_vias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_vias`).
[^metadata]: Metadatos de sit:vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_vias/datapackage.json`).
