---
type: "Dataset"
title: "Hospedajes"
description: "Agencia La Paz Maravillosa, Hospedajes, Hoteles, Residenciales"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_hospedajes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_hospedajes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/metadata.json"
    title: "Metadatos de lpm:hospedajes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hospedajes"
    alt_label:
      - "lpm:hospedajes"
      - "geodatosbolivia_lapaz_sit_lpm_hospedajes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_hospedajes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18882
      sha256: "01e4bc2b613f4fe90e857eb442b7f47ed9a6256ca891fe8a30718ec6ffe699be"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_hospedajes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 84016
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_hospedajes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24757
      sha256: "ce10a391775b489527c4f357fb1612da1f90dbd76a6db60e3f5f83618edc748f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.152416, -16.567702, -68.075659, -16.487964]
---

# Hospedajes

Agencia La Paz Maravillosa, Hospedajes, Hoteles, Residenciales

## Ficha técnica

- **Capa original:** `lpm:hospedajes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_hospedajes`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_hospedajes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-68.152416, -16.567702, -68.075659, -16.487964]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_hospedajes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_hospedajes`).
[^metadata]: Metadatos de lpm:hospedajes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_hospedajes/datapackage.json`).
