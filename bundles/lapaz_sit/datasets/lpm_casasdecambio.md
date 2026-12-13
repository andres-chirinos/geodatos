---
type: "Dataset"
title: "Casa de Cambios"
description: "La Paz Maravillosa, Casas de Cambio"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_casasdecambio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_casasdecambio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/metadata.json"
    title: "Metadatos de lpm:casasdecambio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Casa de Cambios"
    alt_label:
      - "lpm:casasdecambio"
      - "geodatosbolivia_lapaz_sit_lpm_casasdecambio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_casasdecambio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5671
      sha256: "6a4c466ee6542bb908f949a9480e0870cf74de2890565090ca48f5dcb797b5c7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_casasdecambio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9642
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_casasdecambio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19017
      sha256: "e15b4653bfbec56c8be8661aded7067d36de693f335eddd5ad2a7015a838001e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140967, -16.509127, -68.124834, -16.488675]
---

# Casa de Cambios

La Paz Maravillosa, Casas de Cambio

## Ficha técnica

- **Capa original:** `lpm:casasdecambio`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_casasdecambio`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_casasdecambio)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.140967, -16.509127, -68.124834, -16.488675]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_casasdecambio) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_casasdecambio`).
[^metadata]: Metadatos de lpm:casasdecambio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_casasdecambio/datapackage.json`).
