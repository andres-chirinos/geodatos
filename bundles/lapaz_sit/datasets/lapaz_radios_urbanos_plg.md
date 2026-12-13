---
type: "Dataset"
title: "Radios Urbanos"
description: "Radio Urbano y Suburbano Ley No. 453 de 27 de diciembre de 1968"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/metadata.json"
    title: "Metadatos de lapaz:radios_urbanos_plg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Radios Urbanos"
    alt_label:
      - "lapaz:radios_urbanos_plg"
      - "geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3710
      sha256: "5a70dfab03d71e4cad3dcebeef207b975bfa252a3090d16f17f19a771d53ad3a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2074
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29527
      sha256: "007ca1b55695b6f2e0fc1087ae8e82f6a7edd4d7024245bee8502c3ab9f7ed04"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.313568, -16.661835, -68.00288, -16.357113]
---

# Radios Urbanos

Radio Urbano y Suburbano Ley No. 453 de 27 de diciembre de 1968

## Ficha técnica

- **Capa original:** `lapaz:radios_urbanos_plg`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.313568, -16.661835, -68.00288, -16.357113]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_radios_urbanos_plg`).
[^metadata]: Metadatos de lapaz:radios_urbanos_plg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_radios_urbanos_plg/datapackage.json`).
