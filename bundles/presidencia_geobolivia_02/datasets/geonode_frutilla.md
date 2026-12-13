---
type: "Dataset"
title: "Producción de Frutilla en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Yungas del Norte y el Altiplano del Departamento. Se identifica una zona de producción que abarca desde el este, Nor-este de la zona de los Yungas del Norte, hasta el este de la zona del Altiplano Norte. Los municipios de Irupa…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frutilla"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frutilla)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/metadata.json"
    title: "Metadatos de geonode:frutilla en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Frutilla en el Departamento de La Paz"
    alt_label:
      - "geonode:frutilla"
      - "geodatosbolivia_presidencia_geobolivia_geonode_frutilla"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frutilla/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 345073
      sha256: "51eaefb538045bf91eeecf30b9faa71c239a61850b10cfe32089a7451b32a957"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frutilla/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 747950
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frutilla/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99096
      sha256: "d0f6ac1b2f0b2a5c871c7fcb12b6483e75657de21e4d5af7d5f1e062bd755bbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728403, -17.312575, -66.732113, -15.560989]
---

# Producción de Frutilla en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Yungas del Norte y el Altiplano del Departamento. Se identifica una zona de producción que abarca desde el este, Nor-este de la zona de los Yungas del Norte, hasta el este de la zona del Altiplano Norte. Los municipios de Irupana, Coripata y Yanacachi representan a los municipios con mayor producción de Frutilla, con más del 92, % del total. Sobresale con una producción significativa el municipio de Irupana, su producción es el 55% del total departamental.

## Ficha técnica

- **Capa original:** `geonode:frutilla`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_frutilla`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frutilla)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.728403, -17.312575, -66.732113, -15.560989]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frutilla) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frutilla`).
[^metadata]: Metadatos de geonode:frutilla en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frutilla/datapackage.json`).
