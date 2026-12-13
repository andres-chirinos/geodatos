---
type: "Dataset"
title: "Localización de vias"
description: "Capa vectorial sit:ubicacionvias2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_ubicacionvias2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_ubicacionvias2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/metadata.json"
    title: "Metadatos de sit:ubicacionvias2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de vias"
    alt_label:
      - "sit:ubicacionvias2"
      - "geodatosbolivia_lapaz_sit_sit_ubicacionvias2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_ubicacionvias2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 295021
      sha256: "6a6c991d734d5294595c4f836ba08cdc33d49f0310507fa47f167c06d668ef60"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_ubicacionvias2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1745356
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_ubicacionvias2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 161686
      sha256: "e05eb41cea65ee3beed42ef49e298b610f2b1adba7e58284be5a97a4b761bda9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170663, -16.604586, -68.026179, -16.436225]
---

# Localización de vias

Capa vectorial sit:ubicacionvias2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ubicacionvias2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_ubicacionvias2`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_ubicacionvias2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170663, -16.604586, -68.026179, -16.436225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_ubicacionvias2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_ubicacionvias2`).
[^metadata]: Metadatos de sit:ubicacionvias2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_ubicacionvias2/datapackage.json`).
