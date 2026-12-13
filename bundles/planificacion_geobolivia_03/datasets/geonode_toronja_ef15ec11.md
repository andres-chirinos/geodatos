---
type: "Dataset"
title: "Producción de Toronja en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, entre el centro, sur y este. También existe una zona de producción con po…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/metadata.json"
    title: "Metadatos de geonode:toronja_ef15ec11 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Toronja en el Departamento de La Paz"
    alt_label:
      - "geonode:toronja_ef15ec11"
      - "geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 553853
      sha256: "3698dd8ed5fa3476e2881a5e0e4e53adcf6b59197cf6d27ad70aa5703b99873a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1464548
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97891
      sha256: "c7b4fd8b2f8de29015398d3c7db188ef2da7840c9d98d8db4efc00c39818f183"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -16.795469, -66.795423, -11.849681]
---

# Producción de Toronja en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, entre el centro, sur y este. También existe una zona de producción con potencial en el sur-este de la zona de la Amazonia. Los municipios de Palos Blancos, San Buenaventura, Teoponte y Guanay, representan a los municipios con mayor producción de toronja, con el 89% del total. Sobresale como principal productor de toronja el municipio de Palos Blancos con el 73% de la producción en el departamento.

## Ficha técnica

- **Capa original:** `geonode:toronja_ef15ec11`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.115222, -16.795469, -66.795423, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_toronja_ef15ec11`).
[^metadata]: Metadatos de geonode:toronja_ef15ec11 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_toronja_ef15ec11/datapackage.json`).
