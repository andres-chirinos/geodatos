---
type: "Dataset"
title: "Compilacion Predios 2011"
description: "Capa vectorial catastro:lotes2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotes2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotes2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/metadata.json"
    title: "Metadatos de catastro:lotes2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Compilacion Predios 2011"
    alt_label:
      - "catastro:lotes2"
      - "geodatosbolivia_lapaz_sit_catastro_lotes2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotes2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 567180
      sha256: "ca14983a848dbbf8cd3897b991d0c5778264ec8acdbf47b471686d97505dc7f5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotes2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2333775
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotes2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 278807
      sha256: "415dd342a1d122a52a65a9b5a0a6d84c30f2a2c7da746c1032a9273d0f417a38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161337, -16.553485, -68.027572, -16.445878]
---

# Compilacion Predios 2011

Capa vectorial catastro:lotes2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:lotes2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_lotes2`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotes2)[^archive]
- **Fecha de archivado:** `2026-09-21`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.161337, -16.553485, -68.027572, -16.445878]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotes2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotes2`).
[^metadata]: Metadatos de catastro:lotes2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotes2/datapackage.json`).
