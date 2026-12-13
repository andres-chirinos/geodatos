---
type: "Dataset"
title: "vw_patrimonio_historico"
description: "Capa vectorial sit:vw_patrimonio_historico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/metadata.json"
    title: "Metadatos de sit:vw_patrimonio_historico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_patrimonio_historico"
    alt_label:
      - "sit:vw_patrimonio_historico"
      - "geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 104776
      sha256: "3fdd2fb2d06d128e507d41c2e4632b1a1b8b851001b3afcd079b6f627581f67b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 559553
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43301
      sha256: "f544a5521886f3a4601fc267a7dda57586c5e70d000f6ba46c5ba623aa344681"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16007, -16.539352, -68.070304, -16.468539]
---

# vw_patrimonio_historico

Capa vectorial sit:vw_patrimonio_historico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:vw_patrimonio_historico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 291
- **Extensión WGS84:** `[-68.16007, -16.539352, -68.070304, -16.468539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_vw_patrimonio_historico`).
[^metadata]: Metadatos de sit:vw_patrimonio_historico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_vw_patrimonio_historico/datapackage.json`).
