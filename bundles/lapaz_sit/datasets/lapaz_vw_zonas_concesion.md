---
type: "Dataset"
title: "vw_zonas_concesion"
description: "Capa vectorial lapaz:vw_zonas_concesion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/metadata.json"
    title: "Metadatos de lapaz:vw_zonas_concesion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_zonas_concesion"
    alt_label:
      - "lapaz:vw_zonas_concesion"
      - "geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1253396
      sha256: "350d7e9945c91cc9f6255a99844193a2b3d6c5b70b65b13c8cc0164950d46584"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22855680
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 593157
      sha256: "5aed1414dbd2fd932ac0976d6baa0f9357c29d7bfb63a64d70197d66d293a6eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.609294, -67.642373, -15.663419]
---

# vw_zonas_concesion

Capa vectorial lapaz:vw_zonas_concesion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:vw_zonas_concesion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.250526, -16.609294, -67.642373, -15.663419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_vw_zonas_concesion`).
[^metadata]: Metadatos de lapaz:vw_zonas_concesion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vw_zonas_concesion/datapackage.json`).
