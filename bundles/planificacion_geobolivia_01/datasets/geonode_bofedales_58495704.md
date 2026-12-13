---
type: "Dataset"
title: "Bofedales del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial de la distribución y características de los bofedales del territorio nacional. Los Bofedales son un fenómeno natural, por el cual el agua cubre los terrenos, por la ocurrencia de lluvias intensas prolongadas. Elaborado y digitalizado por el Servicio Nacional de Hidrografia N…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/metadata.json"
    title: "Metadatos de geonode:bofedales_58495704 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bofedales del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:bofedales_58495704"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 986166
      sha256: "c24d4320528749b4f30c656d522314c1ec0b153583fa60ceb25da3467c508e96"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1996549
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120051
      sha256: "56ea19b05419f04b06af5c0e70c402b407ca4113cfa937ab0a8a744465d837f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.817066, -21.715577, -57.691149, -11.136713]
---

# Bofedales del Estado Plurinacional de Bolivia (2016)

Información geoespacial de la distribución y características de los bofedales del territorio nacional. Los Bofedales son un fenómeno natural, por el cual el agua cubre los terrenos, por la ocurrencia de lluvias intensas prolongadas. Elaborado y digitalizado por el Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `geonode:bofedales_58495704`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-68.817066, -21.715577, -57.691149, -11.136713]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bofedales_58495704`).
[^metadata]: Metadatos de geonode:bofedales_58495704 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bofedales_58495704/datapackage.json`).
