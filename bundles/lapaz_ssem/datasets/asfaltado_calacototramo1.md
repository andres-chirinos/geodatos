---
type: "Dataset"
title: "calacototramo1"
description: "Capa vectorial asfaltado:calacototramo1 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/metadata.json"
    title: "Metadatos de asfaltado:calacototramo1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "calacototramo1"
    alt_label:
      - "asfaltado:calacototramo1"
      - "geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2862
      sha256: "ff0fbda600e055d27cefd41f253e576e0ba354328745e79c3143a45725af77ac"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2093
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18085
      sha256: "04f596913f56e610c06d380745945b4f1f5896db6e154eaf04915e5dabb313cb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.078081, -16.53939, -68.075279, -16.538938]
---

# calacototramo1

Capa vectorial asfaltado:calacototramo1 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:calacototramo1`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.078081, -16.53939, -68.075279, -16.538938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_calacototramo1`).
[^metadata]: Metadatos de asfaltado:calacototramo1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_calacototramo1/datapackage.json`).
