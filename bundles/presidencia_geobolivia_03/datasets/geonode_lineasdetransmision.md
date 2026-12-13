---
type: "Dataset"
title: "Mapa de las lineas de transmisión de energia en Bolivia_ 2002"
description: "El presente mapa muestra la distribución espacial de las lineas de transmisión de energía de alta y media tensión, las capitales de departamento Oruro, Cochabamba y Santa Cruz están conectadas por líneas de alta tensión de 230 Kw, las demás capitales cuentan unicamente con lineas de alta tensión de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/metadata.json"
    title: "Metadatos de geonode:lineasdetransmision en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las lineas de transmisión de energia en Bolivia_ 2002"
    alt_label:
      - "geonode:lineasdetransmision"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6691
      sha256: "ce563dbe667e32edf2397f28892a80ffe6b7401aafec455289d8c705864f03f1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16740
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28315
      sha256: "f958f9a886d2026958d94be719db36193c49434e394d8285f9db3f4f002b8683"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.153336, -21.938486, -62.976732, -14.880156]
---

# Mapa de las lineas de transmisión de energia en Bolivia_ 2002

El presente mapa muestra la distribución espacial de las lineas de transmisión de energía de alta y media tensión, las capitales de departamento Oruro, Cochabamba y Santa Cruz están conectadas por líneas de alta tensión de 230 Kw, las demás capitales cuentan unicamente con lineas de alta tensión de 115 Kw o de media tensión de 69 Kw. Elaborada por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:lineasdetransmision`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-69.153336, -21.938486, -62.976732, -14.880156]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineasdetransmision`).
[^metadata]: Metadatos de geonode:lineasdetransmision en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineasdetransmision/datapackage.json`).
