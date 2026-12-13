---
type: "Dataset"
title: "sit_paradaspumakatari2021"
description: "Capa vectorial sit:sit_paradaspumakatari2021 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/metadata.json"
    title: "Metadatos de sit:sit_paradaspumakatari2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_paradaspumakatari2021"
    alt_label:
      - "sit:sit_paradaspumakatari2021"
      - "geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19150
      sha256: "894feb5b00ff9305334ff14bcc2dcf72ff42f5ab44f3e4a1f47099f40c7fa6d9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93845
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26499
      sha256: "55f83f4662cbb7d02e8df6cfc5076051b527d9962d275d40eae0732b7fd3cfb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153956, -16.545853, -68.037085, -16.443006]
---

# sit_paradaspumakatari2021

Capa vectorial sit:sit_paradaspumakatari2021 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_paradaspumakatari2021`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 423
- **Extensión WGS84:** `[-68.153956, -16.545853, -68.037085, -16.443006]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_paradaspumakatari2021`).
[^metadata]: Metadatos de sit:sit_paradaspumakatari2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_paradaspumakatari2021/datapackage.json`).
