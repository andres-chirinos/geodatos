---
type: "Dataset"
title: "Concesiones forestales en Bolivia (2006)"
description: "Información geoespacial de los derechos forestales que propuso la Ley 1700 o Ley Forestal en su afán de democratizar el uso del bosque y destinar áreas para el aprovechamiento forestal. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID), del Ministerio de Planificación del D…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/metadata.json"
    title: "Metadatos de geonode:concesiones_forestales_1d4df820 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Concesiones forestales en Bolivia (2006)"
    alt_label:
      - "geonode:concesiones_forestales_1d4df820"
      - "geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37841
      sha256: "c001a1b4eb968e8b0a23b9ee87e6d8fa814c77a2464a2686e1ea1c03bfbb783b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 104061
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50995
      sha256: "9abc70bb6c2509b6d9b2fc10b6de1e776b30e87d611ca901ec48806ae07dad19"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794181]
---

# Concesiones forestales en Bolivia (2006)

Información geoespacial de los derechos forestales que propuso la Ley 1700 o Ley Forestal en su afán de democratizar el uso del bosque y destinar áreas para el aprovechamiento forestal. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID), del Ministerio de Planificación del Desarrolloen el año 2006.

## Ficha técnica

- **Capa original:** `geonode:concesiones_forestales_1d4df820`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_concesiones_forestales_1d4df820`).
[^metadata]: Metadatos de geonode:concesiones_forestales_1d4df820 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_concesiones_forestales_1d4df820/datapackage.json`).
