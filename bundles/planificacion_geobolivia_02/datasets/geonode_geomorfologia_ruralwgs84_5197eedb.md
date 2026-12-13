---
type: "Dataset"
title: "Geomorfológico del área Rural del Municipio de La Paz (2013)"
description: "Información geoespacial y las características de la distribución de las unidades geomorfológicas en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/metadata.json"
    title: "Metadatos de geonode:geomorfologia_ruralwgs84_5197eedb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geomorfológico del área Rural del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:geomorfologia_ruralwgs84_5197eedb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 289195
      sha256: "04022bd079585257ee967483341439537c0a6fd5edd96bbd542914d709ebc225"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 966662
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99652
      sha256: "002cb9d1fc4e321819ff79f76d8d02f4ef14e84f9d6566e6f9eed16e1ab6f1a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242476, -16.608977, -67.622841, -15.766429]
---

# Geomorfológico del área Rural del Municipio de La Paz (2013)

Información geoespacial y las características de la distribución de las unidades geomorfológicas en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:geomorfologia_ruralwgs84_5197eedb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 79
- **Extensión WGS84:** `[-68.242476, -16.608977, -67.622841, -15.766429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_geomorfologia_ruralwgs84_5197eedb`).
[^metadata]: Metadatos de geonode:geomorfologia_ruralwgs84_5197eedb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_geomorfologia_ruralwgs84_5197eedb/datapackage.json`).
