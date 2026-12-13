---
type: "Dataset"
title: "Actualizacion Censo puntos"
description: "Capa vectorial sit:ac_inepuntos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/metadata.json"
    title: "Metadatos de sit:ac_inepuntos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actualizacion Censo puntos"
    alt_label:
      - "sit:ac_inepuntos"
      - "geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 700479
      sha256: "6923b10d6a75752670b0bdc5ceaccf72632c8c53be922aa15e6ee9c7aeaf8d54"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4925934
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193538
      sha256: "5d79b8dd0bc1753e20e446e61ba65c391ac993dd61890ebc285ae65f2658406f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171476, -16.616288, -67.642153, -15.510687]
---

# Actualizacion Censo puntos

Capa vectorial sit:ac_inepuntos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ac_inepuntos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 23368
- **Extensión WGS84:** `[-68.171476, -16.616288, -67.642153, -15.510687]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_inepuntos`).
[^metadata]: Metadatos de sit:ac_inepuntos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_inepuntos/datapackage.json`).
