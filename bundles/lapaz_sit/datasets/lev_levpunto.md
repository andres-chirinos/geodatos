---
type: "Dataset"
title: "Levantamiento punto"
description: "Capa vectorial lev:levpunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpunto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levpunto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/metadata.json"
    title: "Metadatos de lev:levpunto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamiento punto"
    alt_label:
      - "lev:levpunto"
      - "geodatosbolivia_lapaz_sit_lev_levpunto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpunto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 166601
      sha256: "48528ad80b059a5ce1944c9d48ba1dd065c635c16b4998297e8caa754f1fabfa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpunto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1358172
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lev_levpunto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55971
      sha256: "7d95a85ed8d41984715f220e93919c02957486b9f5631507f861f4c448467d55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161447, -16.546962, -68.040166, -16.49594]
---

# Levantamiento punto

Capa vectorial lev:levpunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:levpunto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lev_levpunto`](https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpunto)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.161447, -16.546962, -68.040166, -16.49594]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lev_levpunto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lev_levpunto`).
[^metadata]: Metadatos de lev:levpunto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lev_levpunto/datapackage.json`).
