---
type: "Dataset"
title: "Espacios publicos"
description: "Capa vectorial lapaz:espaciospublicos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/metadata.json"
    title: "Metadatos de lapaz:espaciospublicos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Espacios publicos"
    alt_label:
      - "lapaz:espaciospublicos"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 65600
      sha256: "7a0ae4fb955105eedc8b43abedf2c7a862660d7473ba217b550590e687ed1ed3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 199678
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36889
      sha256: "2ed9e1b8d5631d5bb470a8cbed11f10dc340af32f73ea463a8506953c2586db6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169643, -16.564931, -68.056249, -16.445503]
---

# Espacios publicos

Capa vectorial lapaz:espaciospublicos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:espaciospublicos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 173
- **Extensión WGS84:** `[-68.169643, -16.564931, -68.056249, -16.445503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_espaciospublicos`).
[^metadata]: Metadatos de lapaz:espaciospublicos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_espaciospublicos/datapackage.json`).
