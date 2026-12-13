---
type: "Dataset"
title: "Precipitacion anual media de la cuenca del altiplano del departamento de La Paz (1998)"
description: "Información geoespacial de las isoyetas de precipitación media que se encuentran en un rango de 350mm a 800mm en el Altiplano de La Paz. El mapa fue realizado a partir de los datos de precipitación de las estaciones meteorológicas. Procesado por el Proyecto de Zonificación Agroecológica y Estableci…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/metadata.json"
    title: "Metadatos de geonode:lluvia_9783608d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Precipitacion anual media de la cuenca del altiplano del departamento de La Paz (1998)"
    alt_label:
      - "geonode:lluvia_9783608d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31569
      sha256: "128ddc346f79bc94ef3d8e7365528ba57e7fbd1e0473a56f572990edb75ed22b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73706
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46561
      sha256: "f847be3e326138579ee69a59be43b19b98946f9370a14d805f5f7947e57ba995"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64868, -18.058197, -67.463945, -14.659042]
---

# Precipitacion anual media de la cuenca del altiplano del departamento de La Paz (1998)

Información geoespacial de las isoyetas de precipitación media que se encuentran en un rango de 350mm a 800mm en el Altiplano de La Paz. El mapa fue realizado a partir de los datos de precipitación de las estaciones meteorológicas. Procesado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG, en el año 1998 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lluvia_9783608d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.64868, -18.058197, -67.463945, -14.659042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lluvia_9783608d`).
[^metadata]: Metadatos de geonode:lluvia_9783608d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lluvia_9783608d/datapackage.json`).
