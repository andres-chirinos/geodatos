---
type: "Dataset"
title: "Ríos del Municipio de La Paz (2013)"
description: "Información geoespacial del sistema de ríos que presenta el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/metadata.json"
    title: "Metadatos de geonode:riosmunicipiowgs84_819943d8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:riosmunicipiowgs84_819943d8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 194947
      sha256: "ded855be45dabf11dd3c33d40055774adb2260f061e8ec110e2f7a09d6e0fa85"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 593418
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 104453
      sha256: "f2ff93af6beb85fcc889b86be853a0404cb48ab653e1041b7b51703e27dfa646"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.356144, -16.742275, -67.312581, -15.247925]
---

# Ríos del Municipio de La Paz (2013)

Información geoespacial del sistema de ríos que presenta el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:riosmunicipiowgs84_819943d8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 493
- **Extensión WGS84:** `[-68.356144, -16.742275, -67.312581, -15.247925]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riosmunicipiowgs84_819943d8`).
[^metadata]: Metadatos de geonode:riosmunicipiowgs84_819943d8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riosmunicipiowgs84_819943d8/datapackage.json`).
