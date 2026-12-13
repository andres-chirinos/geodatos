---
type: "Dataset"
title: "hypsiboasbalzani"
description: "Capa vectorial geonode:hypsiboasbalzani de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/metadata.json"
    title: "Metadatos de geonode:hypsiboasbalzani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hypsiboasbalzani"
    alt_label:
      - "geonode:hypsiboasbalzani"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 106991
      sha256: "2dffc2678bd0abf44d0eec218966a55ad77e5ffd04c637e322bbea35d1d5c680"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2665876
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136468
      sha256: "a3c1689b144b8cee31739c82b100ddcc81c445405306f321cd3964527833a2a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.974994, -18.208331, -63.216661, -12.624998]
---

# hypsiboasbalzani

Capa vectorial geonode:hypsiboasbalzani de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hypsiboasbalzani`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3116
- **Extensión WGS84:** `[-71.974994, -18.208331, -63.216661, -12.624998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hypsiboasbalzani`).
[^metadata]: Metadatos de geonode:hypsiboasbalzani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hypsiboasbalzani/datapackage.json`).
