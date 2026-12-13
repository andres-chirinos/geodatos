---
type: "Dataset"
title: "sit_lpm_hospitales"
description: "Capa vectorial sit:sit_lpm_hospitales de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/metadata.json"
    title: "Metadatos de sit:sit_lpm_hospitales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_lpm_hospitales"
    alt_label:
      - "sit:sit_lpm_hospitales"
      - "geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7235
      sha256: "289f6d311c83407d7877157b830bd52d38700f9509851f0de4a5a61ac3c20ae1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14569
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20029
      sha256: "02a6feb60d2573a6b54aed01c04be4cbe86ffc9372cb7f19556afeb90d761de6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145853, -16.56011, -68.071658, -16.47102]
---

# sit_lpm_hospitales

Capa vectorial sit:sit_lpm_hospitales de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_lpm_hospitales`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.145853, -16.56011, -68.071658, -16.47102]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_hospitales`).
[^metadata]: Metadatos de sit:sit_lpm_hospitales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_hospitales/datapackage.json`).
