---
type: "Dataset"
title: "Organizaciones Territoriales de Base 2019"
description: "Organizaciones Territoriales de Base 2019, de prueba."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/metadata.json"
    title: "Metadatos de lapaz:otb_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territoriales de Base 2019"
    alt_label:
      - "lapaz:otb_2019"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 644106
      sha256: "8c8f75758ab9bafa9338bf8b3f6803193c7e61430472851b1beb82c99de28e13"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2427870
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 257733
      sha256: "18d201f6acaca6d912d1a3debfb57bf9ca2a259aa660ab8743ead6583a46428f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.616965, -68.01973, -16.42464]
---

# Organizaciones Territoriales de Base 2019

Organizaciones Territoriales de Base 2019, de prueba.

## Ficha técnica

- **Capa original:** `lapaz:otb_2019`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 635
- **Extensión WGS84:** `[-68.17166, -16.616965, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_otb_2019`).
[^metadata]: Metadatos de lapaz:otb_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_otb_2019/datapackage.json`).
