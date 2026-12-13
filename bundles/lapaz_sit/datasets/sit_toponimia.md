---
type: "Dataset"
title: "Toponimia"
description: "Lugares, sitios, edicios, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_toponimia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_toponimia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/metadata.json"
    title: "Metadatos de sit:toponimia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Toponimia"
    alt_label:
      - "sit:toponimia"
      - "geodatosbolivia_lapaz_sit_sit_toponimia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_toponimia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 243771
      sha256: "8823be0b2ac153818ba2d1f385440c80ba616899295d75c8ea5d0ef57ebb1004"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_toponimia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234610
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_toponimia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 91722
      sha256: "190c9155d4b7e6495c682495bafb1cc61c28e1a45a3dc1046513049e080bec7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.277435, -16.618154, -67.64, -15.58268]
---

# Toponimia

Lugares, sitios, edicios, etc.

## Ficha técnica

- **Capa original:** `sit:toponimia`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_toponimia`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_toponimia)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.277435, -16.618154, -67.64, -15.58268]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_toponimia) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_toponimia`).
[^metadata]: Metadatos de sit:toponimia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia/datapackage.json`).
