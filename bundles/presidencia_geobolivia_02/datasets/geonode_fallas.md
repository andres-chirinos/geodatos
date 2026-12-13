---
type: "Dataset"
title: "Mapa de fallas geológicas de Bolivia, 2000"
description: "Este mapa presenta información de la discontinuidad que se forma por fractura en las rocas de la corteza terrestre (fallas), a lo largo de la cual ha habido movimiento de uno de los lados respecto del otro, identificando fallas en territorio boliviano de hasta miles de kilómetros de longitud princi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fallas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fallas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/metadata.json"
    title: "Metadatos de geonode:fallas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de fallas geológicas de Bolivia, 2000"
    alt_label:
      - "geonode:fallas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fallas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fallas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 936554
      sha256: "da27a4908c2511343ac69b856d1d82505932f6060fe4bcc38f1c19dbfef12b48"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fallas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2333535
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fallas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 302794
      sha256: "0744c27b972207c9f60d2ad694eb8b7e8c3af1734a919861c10acba8c7ec9801"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.497983, -22.885401, -57.76888, -13.508393]
---

# Mapa de fallas geológicas de Bolivia, 2000

Este mapa presenta información de la discontinuidad que se forma por fractura en las rocas de la corteza terrestre (fallas), a lo largo de la cual ha habido movimiento de uno de los lados respecto del otro, identificando fallas en territorio boliviano  de hasta miles de kilómetros de longitud principalmente en la Faja Subandina, Cordillera Oriental Altiplano y la cordillera Occidental.  Elaborado por el Servicio Nacional de Geología y Técnico de Minas  (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:fallas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fallas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fallas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3748
- **Extensión WGS84:** `[-69.497983, -22.885401, -57.76888, -13.508393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fallas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fallas`).
[^metadata]: Metadatos de geonode:fallas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fallas/datapackage.json`).
