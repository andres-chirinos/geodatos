---
type: "Dataset"
title: "Monitoreo Coca 2008"
description: "Acuerdo entre Gobierno Nacional y Productores de Hoja de Coca."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_coca2008"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_coca2008)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/metadata.json"
    title: "Metadatos de lapaz:coca2008 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo Coca 2008"
    alt_label:
      - "lapaz:coca2008"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_coca2008"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_coca2008/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2382191
      sha256: "3826fb0e848c29efe4ca95e0a0ff4ae35dce5ed60b4fadb8e2bd10d878646101"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_coca2008/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4744394
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_coca2008/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 370153
      sha256: "fbed8858403d7e5042f0b86ec889069d5bf62cbde275eb6ae41d74c4a50bead0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.846882, -16.719467, -67.052158, -15.933084]
---

# Monitoreo Coca 2008

Acuerdo entre Gobierno Nacional y Productores de Hoja de Coca.

## Ficha técnica

- **Capa original:** `lapaz:coca2008`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_coca2008`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_coca2008)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1711
- **Extensión WGS84:** `[-67.846882, -16.719467, -67.052158, -15.933084]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_coca2008) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_coca2008`).
[^metadata]: Metadatos de lapaz:coca2008 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_coca2008/datapackage.json`).
