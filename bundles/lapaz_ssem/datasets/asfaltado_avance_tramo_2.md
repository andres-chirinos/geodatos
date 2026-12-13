---
type: "Dataset"
title: "avance_tramo_2"
description: "Capa vectorial asfaltado:avance_tramo_2 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/metadata.json"
    title: "Metadatos de asfaltado:avance_tramo_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "avance_tramo_2"
    alt_label:
      - "asfaltado:avance_tramo_2"
      - "geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2063
      sha256: "81a15bfee6b4636515f5cb96917aeed3ff9fb3bf9cada6a1d2e4677c0e2fdab8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 651
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16709
      sha256: "16882b82589c6d6f59d0ce1bfc0ff314e9d838c8caf7a6168341a381bea32bf6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.076764, -16.546671, -68.076399, -16.544889]
---

# avance_tramo_2

Capa vectorial asfaltado:avance_tramo_2 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:avance_tramo_2`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.076764, -16.546671, -68.076399, -16.544889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_2`).
[^metadata]: Metadatos de asfaltado:avance_tramo_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_2/datapackage.json`).
