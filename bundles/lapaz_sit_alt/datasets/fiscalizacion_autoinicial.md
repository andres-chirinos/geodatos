---
type: "Dataset"
title: "Procesos Administrativos de Fiscalizacion"
description: "Procesos de Fiscalizacion con Auto Inicial"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/metadata.json"
    title: "Metadatos de fiscalizacion:autoInicial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Procesos Administrativos de Fiscalizacion"
    alt_label:
      - "fiscalizacion:autoInicial"
      - "geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16764
      sha256: "fe3067ad09fd12052c599e70aa1fe60dd4139cb153c5b6930c4805c1a32ed4c3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89001
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32647
      sha256: "3377201d7f1bd5462620754d0a888520f86aa39f520164218bd2d2e7a459a1f8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167382, -16.600052, -68.046098, -16.451612]
---

# Procesos Administrativos de Fiscalizacion

Procesos de Fiscalizacion con Auto Inicial

## Ficha técnica

- **Capa original:** `fiscalizacion:autoInicial`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 317
- **Extensión WGS84:** `[-68.167382, -16.600052, -68.046098, -16.451612]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_fiscalizacion_autoinicial`).
[^metadata]: Metadatos de fiscalizacion:autoInicial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/fiscalizacion_autoinicial/datapackage.json`).
