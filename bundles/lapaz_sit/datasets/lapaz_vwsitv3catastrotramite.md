---
type: "Dataset"
title: "vwSITv3CatastroTramite"
description: "Capa vectorial lapaz:vwSITv3CatastroTramite de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/metadata.json"
    title: "Metadatos de lapaz:vwSITv3CatastroTramite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwSITv3CatastroTramite"
    alt_label:
      - "lapaz:vwSITv3CatastroTramite"
      - "geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67981
      sha256: "f19238239d56f693289d322a7dd8b9116d7e7bc44da35141dea90a5cd3edcf7a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 803428
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45814
      sha256: "bc9dca0ccbdcd98b515fd4a02a550200890d1cf7ae69cdfbf4395716bb02565d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165824, -16.570362, -68.035766, -16.436706]
---

# vwSITv3CatastroTramite

Capa vectorial lapaz:vwSITv3CatastroTramite de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:vwSITv3CatastroTramite`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1135
- **Extensión WGS84:** `[-68.165824, -16.570362, -68.035766, -16.436706]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_vwsitv3catastrotramite`).
[^metadata]: Metadatos de lapaz:vwSITv3CatastroTramite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_vwsitv3catastrotramite/datapackage.json`).
