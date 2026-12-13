---
type: "Dataset"
title: "sanantonioruta"
description: "Capa vectorial peaton:sanantonioruta de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_sanantonioruta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_sanantonioruta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/metadata.json"
    title: "Metadatos de peaton:sanantonioruta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sanantonioruta"
    alt_label:
      - "peaton:sanantonioruta"
      - "geodatosbolivia_lapaz_ssem_peaton_sanantonioruta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_sanantonioruta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4209
      sha256: "8e861a506b9e17c53cfcc4c13e46e0b996a1de58a1b897f0d44e472733035f8b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_sanantonioruta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6590
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_sanantonioruta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17417
      sha256: "c4ab219f1fc369f4de81954f4fca297cf5b4a555e88e0cd284bb8868f33399d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.119071, -16.502305, -68.105059, -16.493532]
---

# sanantonioruta

Capa vectorial peaton:sanantonioruta de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:sanantonioruta`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_sanantonioruta`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_sanantonioruta)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.119071, -16.502305, -68.105059, -16.493532]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_sanantonioruta) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_sanantonioruta`).
[^metadata]: Metadatos de peaton:sanantonioruta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonioruta/datapackage.json`).
