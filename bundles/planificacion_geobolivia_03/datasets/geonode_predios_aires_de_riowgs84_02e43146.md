---
type: "Dataset"
title: "Predios con Aires de Río en el Municipio de La Paz (2013)"
description: "Información geoespacial de predios con aires de rio en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/metadata.json"
    title: "Metadatos de geonode:predios_aires_de_riowgs84_02e43146 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predios con Aires de Río en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:predios_aires_de_riowgs84_02e43146"
      - "geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 428340
      sha256: "b85c39e2ed937a93b696251acc35c6eaa827cddf1a7739514b25733c3a610c17"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1246713
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 201683
      sha256: "6aa6751d9c76ded5e423e0669b2b992e5806056ee4ce2776b7f14045e14abe7e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167531, -16.562389, -68.029351, -16.432704]
---

# Predios con Aires de Río en el Municipio de La Paz (2013)

Información geoespacial de predios con aires de rio en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:predios_aires_de_riowgs84_02e43146`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1578
- **Extensión WGS84:** `[-68.167531, -16.562389, -68.029351, -16.432704]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_predios_aires_de_riowgs84_02e43146`).
[^metadata]: Metadatos de geonode:predios_aires_de_riowgs84_02e43146 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_predios_aires_de_riowgs84_02e43146/datapackage.json`).
