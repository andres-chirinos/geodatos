---
type: "Dataset"
title: "Aire de rio faja de uso"
description: "Capa vectorial sit:ar_fajadeuso de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/metadata.json"
    title: "Metadatos de sit:ar_fajadeuso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio faja de uso"
    alt_label:
      - "sit:ar_fajadeuso"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 988396
      sha256: "5584aae2549ccc71e107e93a5380c603e042deefd46d42e8d3bbad3f4f145e07"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2963186
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 197529
      sha256: "b1d94152b2207c9720336129d91eab470021b79f487b9ff8821ae3788304c562"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170353, -16.56199, -68.033944, -16.444247]
---

# Aire de rio faja de uso

Capa vectorial sit:ar_fajadeuso de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ar_fajadeuso`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1284
- **Extensión WGS84:** `[-68.170353, -16.56199, -68.033944, -16.444247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_fajadeuso`).
[^metadata]: Metadatos de sit:ar_fajadeuso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_fajadeuso/datapackage.json`).
