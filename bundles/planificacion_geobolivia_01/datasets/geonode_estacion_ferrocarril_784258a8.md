---
type: "Dataset"
title: "Estaciones de Ferrocarril Sudamérica COSIPLAN (2015)"
description: "Puntos que representan la ubicación geográfica de estaciones de ferrocarril que forman parte de una red utilizada para el transporte de pasajeros y/o bienes. Contiene entre otras informaciones: nombre, uso, condición operacional, etc. Elaborado por el equipo técnico del SIG - COSIPLAN, (Sistemas de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/metadata.json"
    title: "Metadatos de geonode:estacion_ferrocarril_784258a8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Ferrocarril Sudamérica COSIPLAN (2015)"
    alt_label:
      - "geonode:estacion_ferrocarril_784258a8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 238277
      sha256: "bd65a0424942cfc88a6ac655d348e68c8a8b7f9cd0d32fa9834d13dfd52e5a7c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1537746
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110082
      sha256: "a190d4f4af11b151bdd8f31e19a7906a87546ccdccf445c8df1f73433a16a3aa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.846769, -47.755143, -34.828712, 10.486352]
---

# Estaciones de Ferrocarril Sudamérica COSIPLAN (2015)

Puntos que representan la ubicación geográfica de estaciones de ferrocarril que forman parte de una red utilizada para el transporte de pasajeros y/o bienes. Contiene entre otras informaciones: nombre, uso, condición operacional, etc. Elaborado por el equipo técnico del SIG - COSIPLAN, (Sistemas de Información Geográfica del Consejo Suramericano de Infraestructura y Planeamiento) con datos obtenidos de los diferentes países miembros de la UNASUR, con datos del año 2015.

## Ficha técnica

- **Capa original:** `geonode:estacion_ferrocarril_784258a8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4228
- **Extensión WGS84:** `[-79.846769, -47.755143, -34.828712, 10.486352]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacion_ferrocarril_784258a8`).
[^metadata]: Metadatos de geonode:estacion_ferrocarril_784258a8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_ferrocarril_784258a8/datapackage.json`).
