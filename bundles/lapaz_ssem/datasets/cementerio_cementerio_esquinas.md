---
type: "Dataset"
title: "cementerio_esquinas"
description: "Capa vectorial cementerio:cementerio_esquinas de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/metadata.json"
    title: "Metadatos de cementerio:cementerio_esquinas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cementerio_esquinas"
    alt_label:
      - "cementerio:cementerio_esquinas"
      - "geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13604
      sha256: "c2fa3fe6718120fa86fd588d38780a19cef6ac9b60f21dcede5f46d2a8aa6989"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66906
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20308
      sha256: "8a52409f629920cf20b0c256696c02aefc5f14370f7953e4fced48f899fba5c3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15351, -16.497705, -68.149051, -16.495616]
---

# cementerio_esquinas

Capa vectorial cementerio:cementerio_esquinas de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cementerio:cementerio_esquinas`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas`](https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 378
- **Extensión WGS84:** `[-68.15351, -16.497705, -68.149051, -16.495616]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_esquinas`).
[^metadata]: Metadatos de cementerio:cementerio_esquinas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_esquinas/datapackage.json`).
