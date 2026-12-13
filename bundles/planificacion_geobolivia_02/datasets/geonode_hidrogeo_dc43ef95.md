---
type: "Dataset"
title: "Hidrogeológico de la cuenca del altiplano del departamento de La Paz (1998)"
description: "Información geoespacial de las diferentes formaciones geológicas, para la gestión estratégica de los recursos hídricos, representan la morfología de las napas freáticas, los flujos, reservorios, acuíferos, localización y sus niveles de base, obtenidas a partir de las curvas hidrohipsas, determinada…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/metadata.json"
    title: "Metadatos de geonode:hidrogeo_dc43ef95 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidrogeológico de la cuenca del altiplano del departamento de La Paz (1998)"
    alt_label:
      - "geonode:hidrogeo_dc43ef95"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118450
      sha256: "0a3f249f61223a92dac9228450324058ec582c1cbd87bb705d3f32041414c2c6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 400344
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 125167
      sha256: "796375a9fdc794c900e906cf4fc1c7eb069be3f4589b86475f201423e3ebf195"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643888, -18.059976, -67.461383, -14.655634]
---

# Hidrogeológico de la cuenca del altiplano del departamento de La Paz (1998)

Información geoespacial de las diferentes formaciones geológicas, para la gestión estratégica de los recursos hídricos, representan la morfología de las napas freáticas, los flujos, reservorios, acuíferos, localización y sus niveles de base, obtenidas a partir de las curvas hidrohipsas, determinadas condiciones que cambian con el paso del tiempo. Procesado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG en el año 1998 a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:hidrogeo_dc43ef95`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.643888, -18.059976, -67.461383, -14.655634]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hidrogeo_dc43ef95`).
[^metadata]: Metadatos de geonode:hidrogeo_dc43ef95 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hidrogeo_dc43ef95/datapackage.json`).
