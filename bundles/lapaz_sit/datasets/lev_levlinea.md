---
type: "Dataset"
title: "Levantamientos lineales"
description: "Levantamientos lineales como ejes de via, cordones de acera, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levlinea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levlinea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/metadata.json"
    title: "Metadatos de lev:levlinea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamientos lineales"
    alt_label:
      - "lev:levlinea"
      - "geodatosbolivia_lapaz_sit_lev_levlinea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levlinea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 546184
      sha256: "ec5dcd95d4baacd34fadec50e3faa0270d1ee461691bcee38a07c029dd802955"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levlinea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2568482
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levlinea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147878
      sha256: "ab973c99639c15d027825e14051791e5812ead7eba19fed704426cef9d4d18f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171139, -16.553539, -68.022047, -16.463434]
---

# Levantamientos lineales

Levantamientos lineales como ejes de via, cordones de acera, etc.

## Ficha técnica

- **Capa original:** `lev:levlinea`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lev_levlinea`](https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levlinea)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.171139, -16.553539, -68.022047, -16.463434]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levlinea) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levlinea`).
[^metadata]: Metadatos de lev:levlinea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levlinea/datapackage.json`).
