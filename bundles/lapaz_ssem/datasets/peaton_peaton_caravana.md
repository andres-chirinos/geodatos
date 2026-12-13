---
type: "Dataset"
title: "peaton_caravana"
description: "Capa vectorial peaton:peaton_caravana de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_peaton_caravana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_peaton_caravana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/metadata.json"
    title: "Metadatos de peaton:peaton_caravana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "peaton_caravana"
    alt_label:
      - "peaton:peaton_caravana"
      - "geodatosbolivia_lapaz_ssem_peaton_peaton_caravana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_peaton_caravana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3423
      sha256: "2869bec10cb8992ef7bdc1a92e20bee4250a29a09f3a8c8305effa02a65c7097"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_peaton_caravana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3439
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_peaton_caravana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17741
      sha256: "c9fef830775f540521e2c4ea29ed0b199f798d35a2a8a9a2c78277862408850e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153473, -16.519979, -68.11644, -16.508277]
---

# peaton_caravana

Capa vectorial peaton:peaton_caravana de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:peaton_caravana`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_peaton_caravana`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_peaton_caravana)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.153473, -16.519979, -68.11644, -16.508277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_peaton_caravana) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_peaton_caravana`).
[^metadata]: Metadatos de peaton:peaton_caravana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_peaton_caravana/datapackage.json`).
