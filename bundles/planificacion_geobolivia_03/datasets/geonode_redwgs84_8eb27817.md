---
type: "Dataset"
title: "Red del Municipio de La Paz (2013)"
description: "Información geoespacial de la red tipo principal del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/metadata.json"
    title: "Metadatos de geonode:redwgs84_8eb27817 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:redwgs84_8eb27817"
      - "geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3302
      sha256: "199972a1b74a06394af39333e622505c4bcc3fbcc52f5fe4e87b069a96c3da07"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5415
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20169
      sha256: "5321e54a71ea1b2f5e094058182fca562ab1e378c8387e2e231a5255592e879b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161059, -16.573612, -68.04805, -16.459217]
---

# Red del Municipio de La Paz (2013)

Información geoespacial de la red tipo principal del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:redwgs84_8eb27817`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.161059, -16.573612, -68.04805, -16.459217]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redwgs84_8eb27817`).
[^metadata]: Metadatos de geonode:redwgs84_8eb27817 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redwgs84_8eb27817/datapackage.json`).
