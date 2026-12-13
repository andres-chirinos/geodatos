---
type: "Dataset"
title: "Comunidades acceso salud"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/metadata.json"
    title: "Metadatos de geonode:comunidades_acceso_salud_5308106e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades acceso salud"
    alt_label:
      - "geonode:comunidades_acceso_salud_5308106e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1063639
      sha256: "ccccb8ddb168cd72908c9ebd0a1b79776eb9b07d30b94a2283af488c9803e0a3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6157292
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 443052
      sha256: "20bfff2d0f7c8a6b643926bcb6f26602850d1e5e3d45ec06b7e749d26ab117f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.636041, -22.8517, -57.505953, -9.699599]
---

# Comunidades acceso salud

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:comunidades_acceso_salud_5308106e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18261
- **Extensión WGS84:** `[-69.636041, -22.8517, -57.505953, -9.699599]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_acceso_salud_5308106e`).
[^metadata]: Metadatos de geonode:comunidades_acceso_salud_5308106e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_acceso_salud_5308106e/datapackage.json`).
