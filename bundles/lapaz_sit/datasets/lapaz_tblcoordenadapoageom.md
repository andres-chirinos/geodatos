---
type: "Dataset"
title: "tblCoordenadaPOAGeom"
description: "Capa vectorial lapaz:tblCoordenadaPOAGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/metadata.json"
    title: "Metadatos de lapaz:tblCoordenadaPOAGeom en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tblCoordenadaPOAGeom"
    alt_label:
      - "lapaz:tblCoordenadaPOAGeom"
      - "geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 360693
      sha256: "1ed10476779f7ab7847cd3029af12bbb7944864e79f975eb5e2971d5d65e4417"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1836377
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 174726
      sha256: "bffba30db501aedf0150a8e936bb38644e992b0c23775730c8d190526c3e5ade"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20314, -16.633165, -67.664521, -15.757706]
---

# tblCoordenadaPOAGeom

Capa vectorial lapaz:tblCoordenadaPOAGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:tblCoordenadaPOAGeom`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.20314, -16.633165, -67.664521, -15.757706]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_tblcoordenadapoageom`).
[^metadata]: Metadatos de lapaz:tblCoordenadaPOAGeom en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_tblcoordenadapoageom/datapackage.json`).
