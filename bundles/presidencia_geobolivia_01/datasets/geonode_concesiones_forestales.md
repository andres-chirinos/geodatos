---
type: "Dataset"
title: "Mapa de concesiones forestales en Bolivia_ 2006"
description: "Este mapa presenta los derechos forestales que propuso la Ley 1700 o Ley Forestal en su afán de democratizar el uso del bosque y destinar áreas para el aprovechamiento forestal. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID), del Ministerio de Planificación del Desarroll…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/metadata.json"
    title: "Metadatos de geonode:concesiones_forestales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de concesiones forestales en Bolivia_ 2006"
    alt_label:
      - "geonode:concesiones_forestales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41064
      sha256: "f69cf61b1da5291279a5ccf470691a18d210403591696370fcaa5eefc0617d95"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 102810
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50953
      sha256: "8356b373473963b7f947d4211017702f2a6aa6a2cc1ac05110274fc0b4766b45"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.457785, -22.21489, -57.758788, -9.794181]
---

# Mapa de concesiones forestales en Bolivia_ 2006

Este mapa presenta los derechos forestales que propuso la Ley 1700 o Ley Forestal en su afán de democratizar el uso del bosque y destinar áreas para el aprovechamiento forestal. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID), del Ministerio de Planificación del Desarrolloen el año 2006.

## Ficha técnica

- **Capa original:** `geonode:concesiones_forestales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-69.457785, -22.21489, -57.758788, -9.794181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concesiones_forestales`).
[^metadata]: Metadatos de geonode:concesiones_forestales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concesiones_forestales/datapackage.json`).
