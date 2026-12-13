---
type: "Dataset"
title: "Localización de Pozos Petroleros YPFB, Bolivia"
description: "Localización de Pozos Petroleros exploratorios y en explotación recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fisca…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/metadata.json"
    title: "Metadatos de geonode:pozos_dd1b8b0a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Pozos Petroleros YPFB, Bolivia"
    alt_label:
      - "geonode:pozos_dd1b8b0a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 100253
      sha256: "4e53c200d0783273e7d63003151ab30a3d5af8d7d113bd951f7cc749d0a285cc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 760767
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46394
      sha256: "3d379a1d0039649ca0690c0a795dcb34494dcb10248fd9c8bd1a4ebb9f45133c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.955172, -22.722694, -58.554572, -11.603312]
---

# Localización de Pozos Petroleros YPFB, Bolivia

Localización de Pozos Petroleros exploratorios y en explotación recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `geonode:pozos_dd1b8b0a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2402
- **Extensión WGS84:** `[-68.955172, -22.722694, -58.554572, -11.603312]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pozos_dd1b8b0a`).
[^metadata]: Metadatos de geonode:pozos_dd1b8b0a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pozos_dd1b8b0a/datapackage.json`).
