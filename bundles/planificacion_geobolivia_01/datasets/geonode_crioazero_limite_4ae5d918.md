---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Límite Cuenca (2020)"
description: "Información geoespacial del límite del área de intervención de la Cuenca del Río Azero ubicada en el Departamento de Chuquisaca, con una superficie de 5.689 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/metadata.json"
    title: "Metadatos de geonode:crioazero_limite_4ae5d918 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Límite Cuenca (2020)"
    alt_label:
      - "geonode:crioazero_limite_4ae5d918"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87151
      sha256: "37409e3004099e318f0eb10d6e6df97b9b3da90bb18adfabd53072eb8b8e852c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 221241
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39341
      sha256: "2b19e6bbbaf0e3484a9f0e3712d7a2a38ad32168d6dbb13ad84421acce84cf14"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Río Azero - Límite Cuenca (2020)

Información geoespacial del límite del área de intervención de la Cuenca del Río Azero ubicada en el Departamento de Chuquisaca, con una superficie de 5.689 Km2. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioazero_limite_4ae5d918`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_limite_4ae5d918`).
[^metadata]: Metadatos de geonode:crioazero_limite_4ae5d918 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_limite_4ae5d918/datapackage.json`).
