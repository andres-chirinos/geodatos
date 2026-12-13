---
type: "Dataset"
title: "Localización de Entidades del Estado Ciudad de La Paz (2017)"
description: "Información geoespacial de la localización de instituciones del Órgano Legislativo, Órgano Ejecutivo (Ministerios, Viceministerios, Entidades; Autárquicas, Descentralizadas y Empresas) y Órgano Electoral del Estado Plurinacional de Bolivia que se encuentran en la Ciudad de La Paz. Elaborado en base…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/metadata.json"
    title: "Metadatos de geonode:entidades_estado_lpz_550a39c7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Entidades del Estado Ciudad de La Paz (2017)"
    alt_label:
      - "geonode:entidades_estado_lpz_550a39c7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20179
      sha256: "e400954c53ebcf230bc4b196f5058b0d25b309b90fb572687f3936b8745acd4b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 88741
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22646
      sha256: "1d1bcd2639b92274c203eb77b1125018413465e7cd6f4a09b12164b040c2c702"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.194177, -16.544949, -68.070849, -16.455027]
---

# Localización de Entidades del Estado Ciudad de La Paz (2017)

Información geoespacial de la localización de instituciones del Órgano Legislativo, Órgano Ejecutivo (Ministerios, Viceministerios, Entidades; Autárquicas, Descentralizadas y Empresas) y Órgano Electoral del Estado Plurinacional de Bolivia que se encuentran en la Ciudad de La Paz. Elaborado en base al “Mapa de Localización de entidades del Estado Plurinacional de Bolivia, 2014” por la Agencia para el Desarrollo de la Sociedad de la Información (ADSIB) y GeoBolivia, actualizado por la Agencia de Gobierno Electrónico y Tecnologías de Información y Comunicación (AGETIC) hasta el 4 de octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:entidades_estado_lpz_550a39c7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 200
- **Extensión WGS84:** `[-68.194177, -16.544949, -68.070849, -16.455027]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_entidades_estado_lpz_550a39c7`).
[^metadata]: Metadatos de geonode:entidades_estado_lpz_550a39c7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_entidades_estado_lpz_550a39c7/datapackage.json`).
