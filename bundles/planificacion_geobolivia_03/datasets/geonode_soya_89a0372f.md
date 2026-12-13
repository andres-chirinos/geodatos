---
type: "Dataset"
title: "Soya"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/metadata.json"
    title: "Metadatos de geonode:soya_89a0372f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Soya"
    alt_label:
      - "geonode:soya_89a0372f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1255334
      sha256: "f9cdc20d129ace7a8c5714c1963c204f487fbac50c3ab7dc75074afee8e99c34"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3262669
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 214460
      sha256: "366b6e60cd6aec404bfe1c24f346041105057f9c04f08aea6a70e6892aa04457"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.011848, -22.346223, -57.454643, -13.759492]
---

# Soya

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:soya_89a0372f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-65.011848, -22.346223, -57.454643, -13.759492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_soya_89a0372f`).
[^metadata]: Metadatos de geonode:soya_89a0372f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_soya_89a0372f/datapackage.json`).
