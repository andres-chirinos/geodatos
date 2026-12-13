---
type: "Dataset"
title: "tblZona"
description: "Capa vectorial lapaz:tblZona_gestion2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/metadata.json"
    title: "Metadatos de lapaz:tblZona_gestion2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tblZona"
    alt_label:
      - "lapaz:tblZona_gestion2019"
      - "geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1171642
      sha256: "cf42ad3970d0bc7cac5d24c190d2b4185e812d603feee9837149b19528dc0763"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23288436
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 488833
      sha256: "d025bf0f7f49f3c03d8e3f6cb9ecf0f841932d2ee2dc17b5892ba37d522872ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.609294, -67.642373, -15.759827]
---

# tblZona

Capa vectorial lapaz:tblZona_gestion2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:tblZona_gestion2019`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.250526, -16.609294, -67.642373, -15.759827]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblzona_gestion2019`).
[^metadata]: Metadatos de lapaz:tblZona_gestion2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblzona_gestion2019/datapackage.json`).
