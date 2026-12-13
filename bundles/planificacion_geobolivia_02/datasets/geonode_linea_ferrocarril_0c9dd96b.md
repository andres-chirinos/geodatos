---
type: "Dataset"
title: "Línea de Ferrocarril Sudamérica COSIPLAN (2015)"
description: "Líneas que representan una o mas vías de ferrocarril que comprende una red utilizada para el transporte de pasajeros y/o bienes. contiene entre otras informaciones: nombre, cantidad de vías, condición operacional, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/metadata.json"
    title: "Metadatos de geonode:linea_ferrocarril_0c9dd96b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Línea de Ferrocarril Sudamérica COSIPLAN (2015)"
    alt_label:
      - "geonode:linea_ferrocarril_0c9dd96b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3937612
      sha256: "5bc877ee4ec1079aba0da7f0008b87089288bf1319185648701666423c3971a7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10835249
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 496996
      sha256: "39a5a3d7c053a157040e37cdc916796d5c414cd6b9ed1cc0c2c9cfecf0db5f35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.846503, -51.885162, -34.826879, 12.245059]
---

# Línea de Ferrocarril Sudamérica COSIPLAN (2015)

Líneas que representan una o mas vías de ferrocarril que comprende una red utilizada para el transporte de pasajeros y/o bienes. contiene entre otras informaciones: nombre, cantidad de vías, condición operacional, etc.

## Ficha técnica

- **Capa original:** `geonode:linea_ferrocarril_0c9dd96b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4030
- **Extensión WGS84:** `[-79.846503, -51.885162, -34.826879, 12.245059]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linea_ferrocarril_0c9dd96b`).
[^metadata]: Metadatos de geonode:linea_ferrocarril_0c9dd96b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linea_ferrocarril_0c9dd96b/datapackage.json`).
