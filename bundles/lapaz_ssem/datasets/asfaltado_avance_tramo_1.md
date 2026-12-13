---
type: "Dataset"
title: "avance_tramo_1"
description: "Capa vectorial asfaltado:avance_tramo_1 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/metadata.json"
    title: "Metadatos de asfaltado:avance_tramo_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "avance_tramo_1"
    alt_label:
      - "asfaltado:avance_tramo_1"
      - "geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2862
      sha256: "872bf077f40176df2158c43ba99406131d3d66344f800c43a3da5b47a08d4ead"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3305
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17370
      sha256: "a9de564aee1ce582ce3e96c54fd6047c03b5568287319fa13b83139a45f2cfe4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.093192, -16.54675, -68.07503, -16.538941]
---

# avance_tramo_1

Capa vectorial asfaltado:avance_tramo_1 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `asfaltado:avance_tramo_1`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1`](https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.093192, -16.54675, -68.07503, -16.538941]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_asfaltado_avance_tramo_1`).
[^metadata]: Metadatos de asfaltado:avance_tramo_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/asfaltado_avance_tramo_1/datapackage.json`).
