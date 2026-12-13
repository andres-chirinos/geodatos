---
type: "Dataset"
title: "Mosaico del área Rural en el Municipio de La Paz"
description: "Información geoespacial del área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/metadata.json"
    title: "Metadatos de geonode:mosaico_area_ruralwgs84_6f4611b5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico del área Rural en el Municipio de La Paz"
    alt_label:
      - "geonode:mosaico_area_ruralwgs84_6f4611b5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 98636
      sha256: "65137e762c9ac68309868fe24e93d476009596cee39fee64aa94bb68ec4ca320"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 346155
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100561
      sha256: "ea728ce78f7f7a7ca08274da8dc9eb575375412e090eb7a47bc20ce611134e31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.559674, -67.623648, -15.497]
---

# Mosaico del área Rural en el Municipio de La Paz

Información geoespacial del área rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mosaico_area_ruralwgs84_6f4611b5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-68.261256, -16.559674, -67.623648, -15.497]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_area_ruralwgs84_6f4611b5`).
[^metadata]: Metadatos de geonode:mosaico_area_ruralwgs84_6f4611b5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_area_ruralwgs84_6f4611b5/datapackage.json`).
