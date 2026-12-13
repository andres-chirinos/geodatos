---
type: "Dataset"
title: "Agencias de Viajes"
description: "Capa vectorial sit:agenciasviajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/metadata.json"
    title: "Metadatos de sit:agenciasviajes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Agencias de Viajes"
    alt_label:
      - "sit:agenciasviajes"
      - "geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10135
      sha256: "bed44efacde6d07b1d9e5cf6b3b48e4ca8b2dcc91109b4081a6fa48d97d7e1a5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42264
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21708
      sha256: "c88e1d5e0e8a36a3108041648f0ab47de269c096d84f4b2cebffe6533b034f1d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140054, -16.546017, -68.051007, -16.468169]
---

# Agencias de Viajes

Capa vectorial sit:agenciasviajes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:agenciasviajes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 74
- **Extensión WGS84:** `[-68.140054, -16.546017, -68.051007, -16.468169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_agenciasviajes`).
[^metadata]: Metadatos de sit:agenciasviajes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciasviajes/datapackage.json`).
