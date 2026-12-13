---
type: "Dataset"
title: "Compilacion Manzanos 2011"
description: "Capa vectorial catastro:manzanas2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_manzanas2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/metadata.json"
    title: "Metadatos de catastro:manzanas2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Compilacion Manzanos 2011"
    alt_label:
      - "catastro:manzanas2"
      - "geodatosbolivia_lapaz_sit_catastro_manzanas2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2489504
      sha256: "019ac0ccdfa51c4e4e7e366795f0a809162502c4125bea9818c7c971eb2b9ee1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6231054
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_manzanas2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 444559
      sha256: "7f62a2f9e9776a05380fb648c3e44cdc0f243ef153346936a18236dca2acf323"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170935, -16.603259, -67.987221, -16.046372]
---

# Compilacion Manzanos 2011

Capa vectorial catastro:manzanas2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:manzanas2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_manzanas2`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170935, -16.603259, -67.987221, -16.046372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_manzanas2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_manzanas2`).
[^metadata]: Metadatos de catastro:manzanas2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_manzanas2/datapackage.json`).
