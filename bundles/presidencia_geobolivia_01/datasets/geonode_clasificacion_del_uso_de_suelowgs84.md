---
type: "Dataset"
title: "Mapa de Clasificación del Uso del Suelo del Municipio de La Paz"
description: "El mapa presenta información espacial de la clasificación del uso de suelo en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/metadata.json"
    title: "Metadatos de geonode:clasificacion_del_uso_de_suelowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Clasificación del Uso del Suelo del Municipio de La Paz"
    alt_label:
      - "geonode:clasificacion_del_uso_de_suelowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1489680
      sha256: "a5a84ac3bd97316878face5a9775e37184a68c0ea6fec7540cfa2d8858eb9078"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4780744
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 337639
      sha256: "7c6cff421e82f7c8c48f1eeb2b95d2e0a849bb03427867fc45680b586d40443b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.542821, -67.623581, -15.496617]
---

# Mapa de Clasificación del Uso del Suelo del Municipio de La Paz

El mapa presenta información espacial de la clasificación del uso de suelo en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:clasificacion_del_uso_de_suelowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.261256, -16.542821, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_clasificacion_del_uso_de_suelowgs84`).
[^metadata]: Metadatos de geonode:clasificacion_del_uso_de_suelowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_clasificacion_del_uso_de_suelowgs84/datapackage.json`).
