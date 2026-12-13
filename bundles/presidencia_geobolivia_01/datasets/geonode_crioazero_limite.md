---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Límite Cuenca, Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río Azero ubicada en el Departamento de Chuquisaca, con una superficie de 5.689 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/metadata.json"
    title: "Metadatos de geonode:crioazero_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Límite Cuenca, Bolivia"
    alt_label:
      - "geonode:crioazero_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 117748
      sha256: "d39e97e70d987463b9cd4241503d30b920dee87431fd82518c557a5e020d3f3b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 221228
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39341
      sha256: "2b19e6bbbaf0e3484a9f0e3712d7a2a38ad32168d6dbb13ad84421acce84cf14"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Río Azero - Límite Cuenca, Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río Azero ubicada en el Departamento de Chuquisaca, con una superficie de 5.689 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioazero_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_limite`).
[^metadata]: Metadatos de geonode:crioazero_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_limite/datapackage.json`).
