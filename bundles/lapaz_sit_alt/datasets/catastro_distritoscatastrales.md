---
type: "Dataset"
title: "Distritos Catastrales"
description: "Distritos Catastrales vigentes en el Municipio de La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/metadata.json"
    title: "Metadatos de catastro:distritoscatastrales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Catastrales"
    alt_label:
      - "catastro:distritoscatastrales"
      - "geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 92917
      sha256: "ff00394391e44e3e30c05534e2cd339b7167a18d186597c94714238253661666"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 352997
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52538
      sha256: "225a7e932aa0c33d1f44907846e931960090888a6d41f747dae0615efd939c97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.243076, -16.609218, -67.648913, -15.546832]
---

# Distritos Catastrales

Distritos Catastrales vigentes en el Municipio de La Paz.

## Ficha técnica

- **Capa original:** `catastro:distritoscatastrales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.243076, -16.609218, -67.648913, -15.546832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales`).
[^metadata]: Metadatos de catastro:distritoscatastrales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales/datapackage.json`).
