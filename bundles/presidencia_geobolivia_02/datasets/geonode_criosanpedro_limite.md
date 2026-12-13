---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Límite Cuenca, Bolivia"
description: "El mapa muestra el límite del área de intervención de la Cuenca del Río San Pedro ubicada principalmente en el Departamento de Potosí, con una superficie de 11.425 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/metadata.json"
    title: "Metadatos de geonode:criosanpedro_limite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Límite Cuenca, Bolivia"
    alt_label:
      - "geonode:criosanpedro_limite"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 327960
      sha256: "5a0f7fd3b73830a71f48a43d07fd6e0bb6eee446b1c1ac6c2e88ab7625620c26"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 629280
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49601
      sha256: "4eb8c227370f7fbdd989c73aa42961eafc97d7b6a9709011f92c3fbb09455c01"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.839073, -19.09554, -65.341841, -17.896681]
---

# Plan Director Cuenca Río San Pedro - Límite Cuenca, Bolivia

El mapa muestra el límite del área de intervención de la Cuenca del Río San Pedro ubicada principalmente en el  Departamento de Potosí, con una superficie de 11.425 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:criosanpedro_limite`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.839073, -19.09554, -65.341841, -17.896681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criosanpedro_limite`).
[^metadata]: Metadatos de geonode:criosanpedro_limite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criosanpedro_limite/datapackage.json`).
