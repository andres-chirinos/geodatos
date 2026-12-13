---
type: "Dataset"
title: "Cantidad de Familias afectadas por lluvia el año (2020)"
description: "Representa la cantidad de viviendas afectadas por lluvias el año 2020, esta información fue generada por el Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/metadata.json"
    title: "Metadatos de geonode:afectacion_lluvia_2020_0af7b6d6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Familias afectadas por lluvia el año (2020)"
    alt_label:
      - "geonode:afectacion_lluvia_2020_0af7b6d6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8255711
      sha256: "347dfad9e51448831b18db784294ed322941818a8f35f512ed0742a0feef8d72"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27801357
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1990936
      sha256: "1439bf1dee5ff2d8cad21b24396f1eecc99426c9572e9b95828bdeee44bd6d3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cantidad de Familias afectadas por lluvia el año (2020)

Representa la cantidad de viviendas afectadas por lluvias el año 2020, esta información fue generada por el Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:afectacion_lluvia_2020_0af7b6d6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2020_0af7b6d6`).
[^metadata]: Metadatos de geonode:afectacion_lluvia_2020_0af7b6d6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2020_0af7b6d6/datapackage.json`).
