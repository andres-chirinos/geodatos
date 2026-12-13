---
type: "Dataset"
title: "curvasDeNivel"
description: "Curvas de Nivel del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/metadata.json"
    title: "Metadatos de Urbanismo:curvasDeNivel en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "curvasDeNivel"
    alt_label:
      - "Urbanismo:curvasDeNivel"
      - "geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11787
      sha256: "c7fa009923d17a1f8806fcee1b4b52845688cdcf1cacb8d3eb22a5020990c0fc"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69150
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.254909, -17.428012, -66.224573, -17.411663]
---

# curvasDeNivel

Curvas de Nivel del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Urbanismo:curvasDeNivel`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-66.254909, -17.428012, -66.224573, -17.411663]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_urbanismo_curvasdenivel`).
[^metadata]: Metadatos de Urbanismo:curvasDeNivel en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/urbanismo_curvasdenivel/datapackage.json`).
