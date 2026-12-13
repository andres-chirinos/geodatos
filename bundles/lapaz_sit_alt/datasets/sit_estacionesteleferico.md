---
type: "Dataset"
title: "Estaciones Teleferico"
description: "Capa vectorial sit:estacionesteleferico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/metadata.json"
    title: "Metadatos de sit:estacionesteleferico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Teleferico"
    alt_label:
      - "sit:estacionesteleferico"
      - "geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4918
      sha256: "f407ce45c248f908b2b9983c1f03b4305bf32b644dbf83afcd302d61154d6770"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10158
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18443
      sha256: "a91ed0dc9bd0cd1e8f00fb16301d22baac38fb21e93f79ab3f4b295bf68acdf8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20973, -16.538144, -68.087256, -16.484512]
---

# Estaciones Teleferico

Capa vectorial sit:estacionesteleferico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:estacionesteleferico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.20973, -16.538144, -68.087256, -16.484512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_estacionesteleferico`).
[^metadata]: Metadatos de sit:estacionesteleferico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_estacionesteleferico/datapackage.json`).
