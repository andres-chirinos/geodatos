---
type: "Dataset"
title: "Municipio computo elecciones2020"
description: "Capa vectorial sit:computopresi2020 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_computopresi2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_computopresi2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/metadata.json"
    title: "Metadatos de sit:computopresi2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipio computo elecciones2020"
    alt_label:
      - "sit:computopresi2020"
      - "geodatosbolivia_lapaz_sit_sit_computopresi2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_computopresi2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5993148
      sha256: "276fe21518820ac1df59048cc28192bed9b4a6c4b8be9fd9fb2419f0d7c94db3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_computopresi2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19802568
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_computopresi2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1206017
      sha256: "29863454cf71b7d0df3915ac247264f124502c0eef20b34ab8b9bff6069da8f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Municipio computo elecciones2020

Capa vectorial sit:computopresi2020 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:computopresi2020`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_computopresi2020`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_computopresi2020)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_computopresi2020) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_computopresi2020`).
[^metadata]: Metadatos de sit:computopresi2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_computopresi2020/datapackage.json`).
