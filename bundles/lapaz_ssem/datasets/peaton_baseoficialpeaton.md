---
type: "Dataset"
title: "baseoficialpeaton"
description: "Capa vectorial peaton:baseoficialpeaton de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/metadata.json"
    title: "Metadatos de peaton:baseoficialpeaton en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "baseoficialpeaton"
    alt_label:
      - "peaton:baseoficialpeaton"
      - "geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15672
      sha256: "8491aaf795def9d2ec99afa078e29cba8dd2a17c63fda3f3ad6ab6349241d027"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66830
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23348
      sha256: "e7a3c09a66d0a83ef77ad0b07cab242f87c6839cdbabb7308149fffe399626ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166435, -16.57738, -68.063323, -16.46259]
---

# baseoficialpeaton

Capa vectorial peaton:baseoficialpeaton de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:baseoficialpeaton`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-68.166435, -16.57738, -68.063323, -16.46259]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_baseoficialpeaton`).
[^metadata]: Metadatos de peaton:baseoficialpeaton en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_baseoficialpeaton/datapackage.json`).
