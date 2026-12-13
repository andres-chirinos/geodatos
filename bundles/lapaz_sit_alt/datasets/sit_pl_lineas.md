---
type: "Dataset"
title: "Planimetria linea"
description: "Capa vectorial sit:pl_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pl_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_pl_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/metadata.json"
    title: "Metadatos de sit:pl_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetria linea"
    alt_label:
      - "sit:pl_lineas"
      - "geodatosbolivia_lapaz_sit_alt_sit_pl_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pl_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10421074
      sha256: "2438a884115b8cdd1b1b69ec10c86527872a0345583c53e3204c777dff4e801c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pl_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47128639
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pl_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2250894
      sha256: "fb5592778d92fb530a51de510588ecb0a1f2c72caec1fc5647403cdaca27c2e3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171121, -16.615352, -68.02277, -16.421125]
---

# Planimetria linea

Capa vectorial sit:pl_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:pl_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_pl_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pl_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.171121, -16.615352, -68.02277, -16.421125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_pl_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pl_lineas`).
[^metadata]: Metadatos de sit:pl_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pl_lineas/datapackage.json`).
