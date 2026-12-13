---
type: "Dataset"
title: "Hoteles y Hostales"
description: "Capa vectorial sit:hoteleshostales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/metadata.json"
    title: "Metadatos de sit:hoteleshostales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hoteles y Hostales"
    alt_label:
      - "sit:hoteleshostales"
      - "geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21676
      sha256: "f32c999767d8c5a99fd5207f7c0615eb9b60e9346899d82c68e99ba91ce5dcf3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129620
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26332
      sha256: "c15f05b13111efacc0e63455104fd4624b376288c0b81ab1e9af2808207f30fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.154805, -16.567702, -68.072152, -16.115763]
---

# Hoteles y Hostales

Capa vectorial sit:hoteleshostales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:hoteleshostales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 258
- **Extensión WGS84:** `[-68.154805, -16.567702, -68.072152, -16.115763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_hoteleshostales`).
[^metadata]: Metadatos de sit:hoteleshostales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_hoteleshostales/datapackage.json`).
