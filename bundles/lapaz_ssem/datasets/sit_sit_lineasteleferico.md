---
type: "Dataset"
title: "sit_lineasteleferico"
description: "Capa vectorial sit:sit_lineasteleferico de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/metadata.json"
    title: "Metadatos de sit:sit_lineasteleferico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_lineasteleferico"
    alt_label:
      - "sit:sit_lineasteleferico"
      - "geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2892
      sha256: "1a80d31288736916d8f9c31fc365929533054b45b7149504dccfd47dc85b1c39"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3059
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18664
      sha256: "454017f02d7f69884d28a6f7db07ac7a9d5166da30db2d6f06be875546feac0c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.20973, -16.538144, -68.087256, -16.484512]
---

# sit_lineasteleferico

Capa vectorial sit:sit_lineasteleferico de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_lineasteleferico`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.20973, -16.538144, -68.087256, -16.484512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lineasteleferico`).
[^metadata]: Metadatos de sit:sit_lineasteleferico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lineasteleferico/datapackage.json`).
