---
type: "Dataset"
title: "vwInfraestructura"
description: "Capa vectorial Educacion:vwInfraestructura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_educacion_vwinfraestructura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_educacion_vwinfraestructura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/metadata.json"
    title: "Metadatos de Educacion:vwInfraestructura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwInfraestructura"
    alt_label:
      - "Educacion:vwInfraestructura"
      - "geodatosbolivia_lapaz_sit_educacion_vwinfraestructura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_educacion_vwinfraestructura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 90362
      sha256: "819daf03549bc13da00573c57fb937bd85373b9ed533d81bd9736e90417425a0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_educacion_vwinfraestructura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2054335
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_educacion_vwinfraestructura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43498
      sha256: "8981738bff03c87105238f0adff1783d25ae2ba7fdd0b45b9ae0848d8b1b7722"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167835, -16.58993, -67.667347, -15.666624]
---

# vwInfraestructura

Capa vectorial Educacion:vwInfraestructura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Educacion:vwInfraestructura`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_educacion_vwinfraestructura`](https://archive.org/details/geodatosbolivia_lapaz_sit_educacion_vwinfraestructura)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 851
- **Extensión WGS84:** `[-68.167835, -16.58993, -67.667347, -15.666624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_educacion_vwinfraestructura) (`https://archive.org/details/geodatosbolivia_lapaz_sit_educacion_vwinfraestructura`).
[^metadata]: Metadatos de Educacion:vwInfraestructura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/educacion_vwinfraestructura/datapackage.json`).
