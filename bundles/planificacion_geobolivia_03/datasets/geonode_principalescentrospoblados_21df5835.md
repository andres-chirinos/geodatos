---
type: "Dataset"
title: "Principales centros poblados en Bolivia (2002)"
description: "Información geoespacial de la distribución geográfica de las principales centros poblados en el territorio boliviano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2012 a escala 1:1000000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/metadata.json"
    title: "Metadatos de geonode:principalescentrospoblados_21df5835 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Principales centros poblados en Bolivia (2002)"
    alt_label:
      - "geonode:principalescentrospoblados_21df5835"
      - "geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31384
      sha256: "737750da8167466ab7f8efaf4420d31a7232e37170e1309d2ba83a13f57f8bcf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 185146
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46724
      sha256: "339be0d334941bda4dcd37b5a5d4f190633cddd9d96cfef714f9b1e38eef8cc7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.562523, -22.882726, -57.71932, -9.698645]
---

# Principales centros poblados en Bolivia (2002)

Información geoespacial de la distribución geográfica de las principales centros poblados en el territorio boliviano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2012 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:principalescentrospoblados_21df5835`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 418
- **Extensión WGS84:** `[-69.562523, -22.882726, -57.71932, -9.698645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_principalescentrospoblados_21df5835`).
[^metadata]: Metadatos de geonode:principalescentrospoblados_21df5835 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_principalescentrospoblados_21df5835/datapackage.json`).
