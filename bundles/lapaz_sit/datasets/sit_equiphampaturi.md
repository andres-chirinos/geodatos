---
type: "Dataset"
title: "Equipamiento Hampaturi"
description: "Capa vectorial sit:equipHampaturi de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_equiphampaturi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_equiphampaturi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/metadata.json"
    title: "Metadatos de sit:equipHampaturi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Equipamiento Hampaturi"
    alt_label:
      - "sit:equipHampaturi"
      - "geodatosbolivia_lapaz_sit_sit_equiphampaturi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_equiphampaturi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16771
      sha256: "a7af1733bf2529ed1b6f7c40bec24c37692e3e77990d1d66094f9346857febc3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_equiphampaturi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83057
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_equiphampaturi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30632
      sha256: "34fd294c50083100ae8ac7663b286558d52b6953dfc3542836f73fb8e17c20ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.148422, -16.55863, -67.943245, -16.323064]
---

# Equipamiento Hampaturi

Capa vectorial sit:equipHampaturi de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:equipHampaturi`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_equiphampaturi`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_equiphampaturi)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 228
- **Extensión WGS84:** `[-68.148422, -16.55863, -67.943245, -16.323064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_equiphampaturi) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_equiphampaturi`).
[^metadata]: Metadatos de sit:equipHampaturi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_equiphampaturi/datapackage.json`).
