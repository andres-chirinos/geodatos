---
type: "Dataset"
title: "bicicultura"
description: "Capa vectorial asfaltado:bicicultura de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_bicicultura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_bicicultura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/metadata.json"
    title: "Metadatos de asfaltado:bicicultura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bicicultura"
    alt_label:
      - "asfaltado:bicicultura"
      - "geodatosbolivia_lapaz_ssem_asfaltado_bicicultura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_bicicultura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10481
      sha256: "0a6f8961284fef757dd7267081ca20b58152104ae4059425221c700c13cfb1c7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_bicicultura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23754
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_bicicultura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20352
      sha256: "66a9c6dfd86a7e60834a209a7369c402984bc6964fd9f924e0ed322e47bd8c6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169151, -16.541725, -68.076706, -16.481966]
---

# bicicultura

Capa vectorial asfaltado:bicicultura de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:bicicultura`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_bicicultura`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_bicicultura)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.169151, -16.541725, -68.076706, -16.481966]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_bicicultura) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_bicicultura`).
[^metadata]: Metadatos de asfaltado:bicicultura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_bicicultura/datapackage.json`).
