---
type: "Dataset"
title: "cementerio_vias"
description: "Capa vectorial cementerio:cementerio_vias de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/metadata.json"
    title: "Metadatos de cementerio:cementerio_vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cementerio_vias"
    alt_label:
      - "cementerio:cementerio_vias"
      - "geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17036
      sha256: "87e4448cb967d33911be1ccef842bd88dcf180bd2fee9d614d2ada95f9cd16d4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83053
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23935
      sha256: "73ab4d50604bba83f3238b24b0f908c718d082ddb91f88fd611de5eb4dacc2d8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153509, -16.497705, -68.149048, -16.495611]
---

# cementerio_vias

Capa vectorial cementerio:cementerio_vias de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cementerio:cementerio_vias`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias`](https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 332
- **Extensión WGS84:** `[-68.153509, -16.497705, -68.149048, -16.495611]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_vias`).
[^metadata]: Metadatos de cementerio:cementerio_vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_vias/datapackage.json`).
