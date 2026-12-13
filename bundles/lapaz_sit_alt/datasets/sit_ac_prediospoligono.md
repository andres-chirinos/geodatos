---
type: "Dataset"
title: "prediospoligono"
description: "Actualizacion de predios para el Censo"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/metadata.json"
    title: "Metadatos de sit:ac_prediospoligono en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "prediospoligono"
    alt_label:
      - "sit:ac_prediospoligono"
      - "geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7239845
      sha256: "02dbdbcd71fbada7cb18c90a093a66d3e341a901d3b2ef51bec42f33f8a65c4f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25993165
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 948555
      sha256: "acd719c1e6bf407a7559cb79ae788086c5a53f1ad914306635ea3ef64ac56f25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242575, -16.608586, -67.64206, -15.499734]
---

# prediospoligono

Actualizacion de predios para el Censo

## Ficha técnica

- **Capa original:** `sit:ac_prediospoligono`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 71726
- **Extensión WGS84:** `[-68.242575, -16.608586, -67.64206, -15.499734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ac_prediospoligono`).
[^metadata]: Metadatos de sit:ac_prediospoligono en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ac_prediospoligono/datapackage.json`).
