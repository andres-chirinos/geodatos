---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Ríos Principales, Bolivia"
description: "El mapa muestra la ubicación de los ríos principales que conforman la Cuenca Río Mizque aproximadamente son 20. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/metadata.json"
    title: "Metadatos de geonode:criomizque_rioprincipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Ríos Principales, Bolivia"
    alt_label:
      - "geonode:criomizque_rioprincipal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 67045
      sha256: "9d93da80fd94012712c69f83a73ccc352dfb2508ca4c1e0f7a04de2ddf146075"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126351
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38724
      sha256: "b1a495707728775dd0272bef644ba89e5f1a0e67260e2360a0b894c21f790674"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.661654, -18.666084, -64.28021, -17.572674]
---

# Plan Director Cuenca Río Mizque - Ríos Principales, Bolivia

El mapa muestra la ubicación de los ríos principales que conforman la Cuenca Río Mizque aproximadamente son 20.  Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_rioprincipal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-65.661654, -18.666084, -64.28021, -17.572674]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_rioprincipal`).
[^metadata]: Metadatos de geonode:criomizque_rioprincipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_rioprincipal/datapackage.json`).
