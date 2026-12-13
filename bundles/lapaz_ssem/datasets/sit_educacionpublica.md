---
type: "Dataset"
title: "educacionpublica"
description: "Capa vectorial sit:educacionpublica de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_educacionpublica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_educacionpublica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/metadata.json"
    title: "Metadatos de sit:educacionpublica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "educacionpublica"
    alt_label:
      - "sit:educacionpublica"
      - "geodatosbolivia_lapaz_ssem_sit_educacionpublica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_educacionpublica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25878
      sha256: "d013efb776daa4c091a3634def3102302695a37781a0a609f71b08cd5a7c3e18"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_educacionpublica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 110240
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_educacionpublica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28308
      sha256: "64b35478c0571ef9867ce9c30722fa5e2e4d62d2e76755a8c0b0f5535591ad14"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166844, -16.589425, -67.669947, -15.667771]
---

# educacionpublica

Capa vectorial sit:educacionpublica de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:educacionpublica`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_educacionpublica`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_educacionpublica)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 219
- **Extensión WGS84:** `[-68.166844, -16.589425, -67.669947, -15.667771]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_educacionpublica) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_educacionpublica`).
[^metadata]: Metadatos de sit:educacionpublica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionpublica/datapackage.json`).
