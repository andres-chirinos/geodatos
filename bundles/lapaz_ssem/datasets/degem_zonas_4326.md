---
type: "Dataset"
title: "zonas_4326"
description: "Capa vectorial DEGEM:zonas_4326 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_4326"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_4326)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/metadata.json"
    title: "Metadatos de DEGEM:zonas_4326 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_4326"
    alt_label:
      - "DEGEM:zonas_4326"
      - "geodatosbolivia_lapaz_ssem_degem_zonas_4326"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_4326/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 229488
      sha256: "8c173b1fdf64ce0b633eba88f786e03144a8e2264a88ea33c6120df15d1256fa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_4326/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 666333
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_4326/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136268
      sha256: "ef19ade83f10fc2af430b2937a9b589353f8ebcacc198625f58906773cbb55f8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# zonas_4326

Capa vectorial DEGEM:zonas_4326 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:zonas_4326`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_zonas_4326`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_4326)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_4326) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_4326`).
[^metadata]: Metadatos de DEGEM:zonas_4326 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_4326/datapackage.json`).
