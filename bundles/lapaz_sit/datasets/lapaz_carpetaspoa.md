---
type: "Dataset"
title: "Carpetas de inversion POAs"
description: "Programas Operativos Anual a nivel de carpetas de inversion"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_carpetaspoa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_carpetaspoa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/metadata.json"
    title: "Metadatos de lapaz:carpetaspoa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_lapaz_carpetaspoa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_carpetaspoa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 491953
      sha256: "c38d4e35acea77db28ebf129dd447082e82935b3b2fc92399f52b074eb5c9ab3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_carpetaspoa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1497030
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_carpetaspoa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 235844
      sha256: "7660306fc1bf40ee56e67f0497e1c603fc60e52ddd2570b0aa6d9fa2859105ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.244782, -16.61313, -67.624718, -15.674373]
---

# Carpetas de inversion POAs

Programas Operativos Anual a nivel de carpetas de inversion

## Ficha técnica

- **Capa original:** `lapaz:carpetaspoa`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_carpetaspoa`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_carpetaspoa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.244782, -16.61313, -67.624718, -15.674373]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_carpetaspoa) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_carpetaspoa`).
[^metadata]: Metadatos de lapaz:carpetaspoa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_carpetaspoa/datapackage.json`).
