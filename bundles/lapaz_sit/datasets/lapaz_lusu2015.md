---
type: "Dataset"
title: "Ley Uso Urbano del Suelo 2015"
description: "Capa vectorial lapaz:lusu2015 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_lusu2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_lusu2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/metadata.json"
    title: "Metadatos de lapaz:lusu2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ley Uso Urbano del Suelo 2015"
    alt_label:
      - "lapaz:lusu2015"
      - "geodatosbolivia_lapaz_sit_lapaz_lusu2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_lusu2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 712684
      sha256: "775045d8d10f1979a057b259c5c7fe2237d8b15e33a59c5930bd97fa48639dca"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_lusu2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2970449
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_lusu2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 385951
      sha256: "8dc0bad8c39f47d38e71800b629ccd9e623aebceb43c0b328f17bd7769437dad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.117037, -16.516505, -68.084656, -16.49341]
---

# Ley Uso Urbano del Suelo 2015

Capa vectorial lapaz:lusu2015 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:lusu2015`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_lusu2015`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_lusu2015)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.117037, -16.516505, -68.084656, -16.49341]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_lusu2015) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_lusu2015`).
[^metadata]: Metadatos de lapaz:lusu2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_lusu2015/datapackage.json`).
