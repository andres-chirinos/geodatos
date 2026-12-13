---
type: "Dataset"
title: "Localización Plantas de Gas y Petróleo"
description: "Localización de Plantas de Gas y Petróleo, recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/metadata.json"
    title: "Metadatos de geonode:plantas_f2d0aad1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Plantas de Gas y Petróleo"
    alt_label:
      - "geonode:plantas_f2d0aad1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3519
      sha256: "87bce8bd5a9ea235305490dd9c97608b22bf9b213cd9cd91d1e80250316f7a8a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5412
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20220
      sha256: "f94649c30674d2fb540b5cd7ba128e33e98e446dc6daa50903a413dba8a03f7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.561588, -21.912156, -62.906793, -16.990467]
---

# Localización Plantas de Gas y Petróleo

Localización de Plantas de Gas y Petróleo, recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `geonode:plantas_f2d0aad1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-64.561588, -21.912156, -62.906793, -16.990467]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_f2d0aad1`).
[^metadata]: Metadatos de geonode:plantas_f2d0aad1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_f2d0aad1/datapackage.json`).
