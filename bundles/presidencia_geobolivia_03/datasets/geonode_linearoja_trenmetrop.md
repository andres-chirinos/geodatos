---
type: "Dataset"
title: "Trazado de la Linea Roja del Tren Metropolitano de Cochabamba"
description: "Trazado de la Linea Roja del Tren Metropolitano de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/metadata.json"
    title: "Metadatos de geonode:linearoja_trenmetrop en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trazado de la Linea Roja del Tren Metropolitano de Cochabamba"
    alt_label:
      - "geonode:linearoja_trenmetrop"
      - "geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2286
      sha256: "58028a6f592181648e0a393952105b4871c6d12250fde1ed93b91fd7b17948f7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 644
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17122
      sha256: "fc9c30daa17b89bc2231989f232f129beb6d27a92e1536585f7d08b9ea0d423d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.154518, -17.466386, -66.118479, -17.410605]
---

# Trazado de la Linea Roja del Tren Metropolitano de Cochabamba

Trazado de la Linea Roja del Tren Metropolitano de Cochabamba

## Ficha técnica

- **Capa original:** `geonode:linearoja_trenmetrop`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.154518, -17.466386, -66.118479, -17.410605]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_linearoja_trenmetrop`).
[^metadata]: Metadatos de geonode:linearoja_trenmetrop en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_linearoja_trenmetrop/datapackage.json`).
