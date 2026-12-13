---
type: "Dataset"
title: "educacionprivada"
description: "Capa vectorial sit:educacionprivada de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_educacionprivada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_educacionprivada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/metadata.json"
    title: "Metadatos de sit:educacionprivada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "educacionprivada"
    alt_label:
      - "sit:educacionprivada"
      - "geodatosbolivia_lapaz_ssem_sit_educacionprivada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_educacionprivada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12254
      sha256: "f9d8050cb71366584f1b28a4e08e655bf64255fa28aa687a5decef2c527837b3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_educacionprivada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43169
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_educacionprivada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23667
      sha256: "545bdb4b714f3c284a8438ee9224947849b44c37396beebd9606840d5f85180e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153326, -16.564334, -68.045692, -16.451748]
---

# educacionprivada

Capa vectorial sit:educacionprivada de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:educacionprivada`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_educacionprivada`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_educacionprivada)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 101
- **Extensión WGS84:** `[-68.153326, -16.564334, -68.045692, -16.451748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_educacionprivada) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_educacionprivada`).
[^metadata]: Metadatos de sit:educacionprivada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_educacionprivada/datapackage.json`).
