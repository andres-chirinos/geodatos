---
type: "Dataset"
title: "cnu_base"
description: "Capa vectorial sit:cnu_base de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_base"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_base)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/metadata.json"
    title: "Metadatos de sit:cnu_base en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cnu_base"
    alt_label:
      - "sit:cnu_base"
      - "geodatosbolivia_lapaz_sit_alt_sit_cnu_base"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_base/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7819553
      sha256: "a849ca73dfa6e076d75e56a5d953d1c17c80db924ba970fbc8da3bccc5a04507"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_base/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59737139
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_base/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2261204
      sha256: "528f618a258d3d03df78787b53d8de0fc59ac389927d5babce859b272d27e945"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169836, -16.594277, -68.040828, -16.464185]
---

# cnu_base

Capa vectorial sit:cnu_base de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:cnu_base`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_cnu_base`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_base)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 55202
- **Extensión WGS84:** `[-68.169836, -16.594277, -68.040828, -16.464185]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_base) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_base`).
[^metadata]: Metadatos de sit:cnu_base en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_base/datapackage.json`).
