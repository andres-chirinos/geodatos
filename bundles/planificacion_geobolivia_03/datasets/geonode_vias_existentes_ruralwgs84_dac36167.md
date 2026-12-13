---
type: "Dataset"
title: "Vías Existentes en el área Rural del Municipio de La Paz (2013)"
description: "Información geoespacial de las vías existentes en el área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/metadata.json"
    title: "Metadatos de geonode:vias_existentes_ruralwgs84_dac36167 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías Existentes en el área Rural del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:vias_existentes_ruralwgs84_dac36167"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1537642
      sha256: "7380a7e7db999bfef25bf0bf3fcb82860a28a2400761cc64c77aabe140c1e39b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3366485
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155189
      sha256: "3f16b0c1784ed96681c0f5f5a945d5f56748f67df8434ef903bd54062d9beedb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.231207, -16.562138, -67.506488, -15.496246]
---

# Vías Existentes en el área Rural del Municipio de La Paz (2013)

Información geoespacial de las vías existentes en el área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:vias_existentes_ruralwgs84_dac36167`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 84
- **Extensión WGS84:** `[-68.231207, -16.562138, -67.506488, -15.496246]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_existentes_ruralwgs84_dac36167`).
[^metadata]: Metadatos de geonode:vias_existentes_ruralwgs84_dac36167 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_existentes_ruralwgs84_dac36167/datapackage.json`).
