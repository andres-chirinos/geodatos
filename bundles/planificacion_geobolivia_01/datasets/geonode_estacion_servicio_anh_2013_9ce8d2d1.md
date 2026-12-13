---
type: "Dataset"
title: "Estaciones de servicio de Bolivia (2013)"
description: "Inormación geoespacial de la localización de estaciones de servicio en todo el territorio nacional, identificando el tipo de carburantes que suministra cada una de las estaciones (gasolina, diésel o GNV). Elaborado con datos actualizados a mayo de 2013 proporcionados por la Agencia Nacional de Hidr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/metadata.json"
    title: "Metadatos de geonode:estacion_servicio_anh_2013_9ce8d2d1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de servicio de Bolivia (2013)"
    alt_label:
      - "geonode:estacion_servicio_anh_2013_9ce8d2d1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77367
      sha256: "70874cac1462da27b6aad5bcad28d5d9a7fdcd7c930d1136404e039366fa67df"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 467505
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46518
      sha256: "13eabef772e968544c651e3ac09b3b26f1086a33a1d5085b0def78a89e7a8312"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.12273, -22.73658, -57.71272, -10.81475]
---

# Estaciones de servicio de Bolivia (2013)

Inormación geoespacial de la localización de estaciones de servicio en todo el territorio nacional, identificando el tipo de carburantes que suministra cada una de las estaciones (gasolina, diésel o GNV). Elaborado con datos actualizados a mayo de 2013 proporcionados por la Agencia Nacional de Hidrocarburos (ANH), entidad encargada de regular, supervisar, controlar y fiscalizar la cadena de hidrocarburos hasta la comercialización de los mismos, verificando el cumplimiento de las obligaciones de los regulados, los derechos de los usuarios y de los consumidores.

## Ficha técnica

- **Capa original:** `geonode:estacion_servicio_anh_2013_9ce8d2d1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 571
- **Extensión WGS84:** `[-69.12273, -22.73658, -57.71272, -10.81475]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estacion_servicio_anh_2013_9ce8d2d1`).
[^metadata]: Metadatos de geonode:estacion_servicio_anh_2013_9ce8d2d1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estacion_servicio_anh_2013_9ce8d2d1/datapackage.json`).
