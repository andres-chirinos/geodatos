---
type: "Dataset"
title: "Catastro trazos"
description: "Catastro trazos fuera de linea"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_trazos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_trazos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/metadata.json"
    title: "Metadatos de catastro:trazos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro trazos"
    alt_label:
      - "catastro:trazos"
      - "geodatosbolivia_lapaz_sit_catastro_trazos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_trazos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12490637
      sha256: "817fc28af88eed19bd578d639797f23c80a3335f5cd7b53f27a471cc5a3988a0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_trazos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43409902
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_trazos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 765340
      sha256: "dc227021eeec9eaff5aa8b709a9227b72b35aae1ae2cd110637debd38325f1b9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171008, -16.594382, -68.010326, -16.436964]
---

# Catastro trazos

Catastro trazos fuera de linea

## Ficha técnica

- **Capa original:** `catastro:trazos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_trazos`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_trazos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.171008, -16.594382, -68.010326, -16.436964]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_trazos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_trazos`).
[^metadata]: Metadatos de catastro:trazos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_trazos/datapackage.json`).
