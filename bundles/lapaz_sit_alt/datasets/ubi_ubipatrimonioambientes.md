---
type: "Dataset"
title: "UBI Patrimonio Ambientes"
description: "Capa vectorial ubi:ubipatrimonioambientes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/metadata.json"
    title: "Metadatos de ubi:ubipatrimonioambientes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UBI Patrimonio Ambientes"
    alt_label:
      - "ubi:ubipatrimonioambientes"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 644170
      sha256: "e049e136a4f761f160b28163355b602956450cd328d11db0d77b6e33fcd84e15"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2741733
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90236
      sha256: "c538572727473332d1e13503442c3805545f00ed234e49b3d1c133620e61a35a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170007, -16.590318, -67.66869, -15.667504]
---

# UBI Patrimonio Ambientes

Capa vectorial ubi:ubipatrimonioambientes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubipatrimonioambientes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1945
- **Extensión WGS84:** `[-68.170007, -16.590318, -67.66869, -15.667504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimonioambientes`).
[^metadata]: Metadatos de ubi:ubipatrimonioambientes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimonioambientes/datapackage.json`).
