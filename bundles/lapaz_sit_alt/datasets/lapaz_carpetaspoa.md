---
type: "Dataset"
title: "Carpetas de inversion POAs"
description: "Programas Operativos Anual a nivel de carpetas de inversion"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/metadata.json"
    title: "Metadatos de lapaz:carpetaspoa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Carpetas de inversion POAs"
    alt_label:
      - "lapaz:carpetaspoa"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3800497
      sha256: "b44134fccbe740315fbcde061a48a5683b78c175f8159bb1b60ae5a10af9b08a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13623993
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1554046
      sha256: "1a007c7a39f8bbd422b53a6462b57cd065622ca112d9377c7ff9646e958b5a45"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.295407, -16.665537, -67.551213, -15.490276]
---

# Carpetas de inversion POAs

Programas Operativos Anual a nivel de carpetas de inversion

## Ficha técnica

- **Capa original:** `lapaz:carpetaspoa`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43221
- **Extensión WGS84:** `[-68.295407, -16.665537, -67.551213, -15.490276]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_carpetaspoa`).
[^metadata]: Metadatos de lapaz:carpetaspoa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_carpetaspoa/datapackage.json`).
