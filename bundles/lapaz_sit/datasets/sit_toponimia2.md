---
type: "Dataset"
title: "Toponimia"
description: "Toponimia, lugares, anotaciones"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_toponimia2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_toponimia2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/metadata.json"
    title: "Metadatos de sit:toponimia2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/datapackage.json"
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
      - "sit:toponimia2"
      - "geodatosbolivia_lapaz_sit_sit_toponimia2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_toponimia2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 252187
      sha256: "af711d2dcb1f00e2e8974a07824e4b4bddfd981afd217992271f636fd426b2f4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_toponimia2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1726180
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_toponimia2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106840
      sha256: "68593d187530015a8038ba979e9f26445af257fd68a76ef25e8cd5e4fbdbe4cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171219, -16.618154, -67.64, -15.58268]
---

# Toponimia

Toponimia, lugares, anotaciones

## Ficha técnica

- **Capa original:** `sit:toponimia2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_toponimia2`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_toponimia2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.171219, -16.618154, -67.64, -15.58268]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_toponimia2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_toponimia2`).
[^metadata]: Metadatos de sit:toponimia2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_toponimia2/datapackage.json`).
