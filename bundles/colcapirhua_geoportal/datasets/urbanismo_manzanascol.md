---
type: "Dataset"
title: "manzanasCol"
description: "Manzanas del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/metadata.json"
    title: "Metadatos de Urbanismo:manzanasCol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "manzanasCol"
    alt_label:
      - "Urbanismo:manzanasCol"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1027041
      sha256: "f0fe83dcdc35dff7b8aa2e66b2f130a893c9afea42f4fe419bc182b8e9de217e"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2835871
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256069, -17.424439, -66.207353, -17.350056]
---

# manzanasCol

Manzanas del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Urbanismo:manzanasCol`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1892
- **Extensión WGS84:** `[-66.256069, -17.424439, -66.207353, -17.350056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_manzanascol`).
[^metadata]: Metadatos de Urbanismo:manzanasCol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_manzanascol/datapackage.json`).
