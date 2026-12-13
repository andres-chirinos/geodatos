---
type: "Dataset"
title: "Vegetación de la cuenca del altiplano del departamento de La Paz (1998)"
description: "Información geoespacial de los diferentes tipos de vegetación existentes en la región de la cuenca del altiplano del Departamento de La Paz. El mapa trata de organizar la información de variables de vegetación (inventarios florísticos y estructurales) para establecer la clasificación de la aptitud…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/metadata.json"
    title: "Metadatos de geonode:veget_3b3ccfac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vegetación de la cuenca del altiplano del departamento de La Paz (1998)"
    alt_label:
      - "geonode:veget_3b3ccfac"
      - "geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 454767
      sha256: "92a2acb8ec07007999cbc99d6be5c1b9cb8f4c3956e1a8425b6ecf64770b3fe7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1560058
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 298193
      sha256: "40b4e31f4f4ef7ed52300c18148a31bf5403f0d05b4b2f0ab9260be993a9be7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643982, -18.059971, -67.46138, -14.655476]
---

# Vegetación de la cuenca del altiplano del departamento de La Paz (1998)

Información geoespacial de los diferentes tipos de vegetación existentes en la región de la cuenca del altiplano del Departamento de La Paz. El mapa trata de organizar la información de variables de vegetación (inventarios florísticos y estructurales) para establecer la clasificación de la aptitud de la tierra, obtenidas mediante un trabajo de campo e información secundaria, identificándose así unidades homogéneas mediante la interpretación de imágenes de satelite LANDSAT TM a escala 1:250.000. Producido por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG, en el año 2002.

## Ficha técnica

- **Capa original:** `geonode:veget_3b3ccfac`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-69.643982, -18.059971, -67.46138, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_veget_3b3ccfac`).
[^metadata]: Metadatos de geonode:veget_3b3ccfac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_veget_3b3ccfac/datapackage.json`).
