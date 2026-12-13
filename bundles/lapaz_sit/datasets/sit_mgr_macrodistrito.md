---
type: "Dataset"
title: "mgr_resumen_macrodistrito"
description: "Capa vectorial sit:mgr_macrodistrito de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/metadata.json"
    title: "Metadatos de sit:mgr_macrodistrito en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_resumen_macrodistrito"
    alt_label:
      - "sit:mgr_macrodistrito"
      - "geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 91925
      sha256: "93c52654e8ca0b87e654b5a70e038986fcf28eb707765e1576d9dd74dfd1aa17"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 274011
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45711
      sha256: "358b1b928e43d3b702517548efcd900f1ccf50c16d83442e250a12d86ce1ebd4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# mgr_resumen_macrodistrito

Capa vectorial sit:mgr_macrodistrito de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_macrodistrito`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_macrodistrito`).
[^metadata]: Metadatos de sit:mgr_macrodistrito en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_macrodistrito/datapackage.json`).
