---
type: "Dataset"
title: "Telecentros092012"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/metadata.json"
    title: "Metadatos de geonode:telecentros092012_3efc8dd3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Telecentros092012"
    alt_label:
      - "geonode:telecentros092012_3efc8dd3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37005
      sha256: "c57184a959844006055ea41e718023b42080bcc28b654272a53531cf78de7279"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 253581
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34751
      sha256: "c639bf162d8dc8a7663eba8bac6bd231e9d18ebc6c350ceb187a16a5c5a93e57"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.48, -22.8, -57.71, -10.34]
---

# Telecentros092012

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:telecentros092012_3efc8dd3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 599
- **Extensión WGS84:** `[-69.48, -22.8, -57.71, -10.34]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_telecentros092012_3efc8dd3`).
[^metadata]: Metadatos de geonode:telecentros092012_3efc8dd3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_telecentros092012_3efc8dd3/datapackage.json`).
