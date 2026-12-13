---
type: "Dataset"
title: "Trazado de la Linea Verde del Tren Metropolitano de Cochabamba"
description: "Trazado de la Linea Verde del Tren Metropolitano de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/metadata.json"
    title: "Metadatos de geonode:lineaverde_trenmetrop en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trazado de la Linea Verde del Tren Metropolitano de Cochabamba"
    alt_label:
      - "geonode:lineaverde_trenmetrop"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2710
      sha256: "4e67500dce8d57706d1331b1a4318232b42c017bad087ca170fd7de2d8e9e961"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 965
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17861
      sha256: "efe74c52fbb3de9aee6cad02443056ab3a4376edb6b65c3e379b568e8aca98d7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.331492, -17.473113, -66.154518, -17.398642]
---

# Trazado de la Linea Verde del Tren Metropolitano de Cochabamba

Trazado de la Linea Verde del Tren Metropolitano de Cochabamba

## Ficha técnica

- **Capa original:** `geonode:lineaverde_trenmetrop`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.331492, -17.473113, -66.154518, -17.398642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineaverde_trenmetrop`).
[^metadata]: Metadatos de geonode:lineaverde_trenmetrop en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineaverde_trenmetrop/datapackage.json`).
