---
type: "Dataset"
title: "cementerio_bloques"
description: "Capa vectorial cementerio:cementerio_bloques de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/metadata.json"
    title: "Metadatos de cementerio:cementerio_bloques en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cementerio_bloques"
    alt_label:
      - "cementerio:cementerio_bloques"
      - "geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87562
      sha256: "8409fd5ba68ebec27e7fa21fe8d962490b3055dd5cc04b0e37868294da195a3c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 565105
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39041
      sha256: "c04b7e5b6d16f20272650af11b19c52fffe13aa593edbd2c68281fe46ba866ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153475, -16.497751, -68.149259, -16.495639]
---

# cementerio_bloques

Capa vectorial cementerio:cementerio_bloques de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cementerio:cementerio_bloques`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques`](https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1188
- **Extensión WGS84:** `[-68.153475, -16.497751, -68.149259, -16.495639]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_cementerio_cementerio_bloques`).
[^metadata]: Metadatos de cementerio:cementerio_bloques en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/cementerio_cementerio_bloques/datapackage.json`).
