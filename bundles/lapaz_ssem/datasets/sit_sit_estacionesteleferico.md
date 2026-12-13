---
type: "Dataset"
title: "sit_estacionesteleferico"
description: "Capa vectorial sit:sit_estacionesteleferico de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/metadata.json"
    title: "Metadatos de sit:sit_estacionesteleferico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_estacionesteleferico"
    alt_label:
      - "sit:sit_estacionesteleferico"
      - "geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4924
      sha256: "368dbc8695bcc9b0449511b0edb1beca46d55534018776701ec0b82565279a54"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10363
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18443
      sha256: "a91ed0dc9bd0cd1e8f00fb16301d22baac38fb21e93f79ab3f4b295bf68acdf8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20973, -16.538144, -68.087256, -16.484512]
---

# sit_estacionesteleferico

Capa vectorial sit:sit_estacionesteleferico de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_estacionesteleferico`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.20973, -16.538144, -68.087256, -16.484512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_estacionesteleferico`).
[^metadata]: Metadatos de sit:sit_estacionesteleferico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_estacionesteleferico/datapackage.json`).
