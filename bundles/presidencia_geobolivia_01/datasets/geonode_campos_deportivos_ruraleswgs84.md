---
type: "Dataset"
title: "Mapa de Campos Deportivos en el Área Rural del Municipio de La Paz"
description: "El mapa presenta información de la localización de los campos deportivos y complejos , en el area rural del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/metadata.json"
    title: "Metadatos de geonode:campos_deportivos_ruraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Campos Deportivos en el Área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:campos_deportivos_ruraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4143
      sha256: "485b514637fcb9c98fbb9b99713f174a0e8d06cce87453f180adc79b46f14df8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5766
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19466
      sha256: "6e6a9ef5d5ca05ab7f1474a294b60529d2ec8d27f338baaac81d22f438485aa6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132644, -16.504988, -67.831287, -16.009674]
---

# Mapa de Campos Deportivos en el Área Rural del Municipio de La Paz

El mapa presenta información de la localización de los campos deportivos  y complejos , en el area rural del Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:campos_deportivos_ruraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-68.132644, -16.504988, -67.831287, -16.009674]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_campos_deportivos_ruraleswgs84`).
[^metadata]: Metadatos de geonode:campos_deportivos_ruraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_campos_deportivos_ruraleswgs84/datapackage.json`).
