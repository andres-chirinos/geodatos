---
type: "Dataset"
title: "Lotes Municipio de La Paz"
description: "Recopilación de lotes del municipio de La Paz, fuentes: Catastro, cartos, mosaicos, restitución."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lotessit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lotessit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/metadata.json"
    title: "Metadatos de sit:lotessit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lotes Municipio de La Paz"
    alt_label:
      - "sit:lotessit"
      - "geodatosbolivia_lapaz_sit_alt_sit_lotessit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lotessit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10890563
      sha256: "9c6a0aefd9d77bc931b467db348fbb208fb534ec9a1f6339a2a12d241cacd4bf"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lotessit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61437539
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lotessit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4095817
      sha256: "e9e545cac888061cbbacf131ab3285137750c7150571eafa3f7742204571a192"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170926, -16.603259, -67.987221, -16.046372]
---

# Lotes Municipio de La Paz

Recopilación de lotes del municipio de La Paz, fuentes: Catastro, cartos, mosaicos, restitución.

## Ficha técnica

- **Capa original:** `sit:lotessit`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lotessit`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lotessit)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170926, -16.603259, -67.987221, -16.046372]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lotessit) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lotessit`).
[^metadata]: Metadatos de sit:lotessit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lotessit/datapackage.json`).
