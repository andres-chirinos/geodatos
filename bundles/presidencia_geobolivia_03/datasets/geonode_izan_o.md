---
type: "Dataset"
title: "Producción de Isaño en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 3 áreas, el área principal se ubica en el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_izan_o"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_izan_o)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/metadata.json"
    title: "Metadatos de geonode:izan_o en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Isaño en el Departamento de La Paz"
    alt_label:
      - "geonode:izan_o"
      - "geodatosbolivia_presidencia_geobolivia_geonode_izan_o"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_izan_o/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 802335
      sha256: "ea0ab567ae44f250d4f901b503fd32d1600b00d5eb43c4419b7b2c9bffff5b83"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_izan_o/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1697685
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_izan_o/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150217
      sha256: "a55bc8b282125fea66f6e3a58ac231761013878b6bbfcc289eeecc4efd103316"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -17.63193, -66.732113, -14.497991]
---

# Producción de Isaño en el Departamento de La Paz

Las zonas de producción de este cultivo se extienden por las zonas de los Yungas del Norte, los Valles Cerrados, el Altiplano Norte y Altiplano Central del Departamento. Las zonas de producción con potencial productivo de este cultivo se distribuyen en 3 áreas, el área principal se ubica en el Altiplano Norte, una segunda área se ubica hacia el nor-oeste de la zona de los Yungas del Norte y la tercera ubicada en el Altiplano Central, del centro hacia el nor-este. En la producción del cultivo de isaño 11 municipios son los que tienen mayor producción, el municipio de La Paz es el mayor productor a nivel departamental llegando al 10% de la producción total.

## Ficha técnica

- **Capa original:** `geonode:izan_o`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_izan_o`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_izan_o)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.364394, -17.63193, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_izan_o) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_izan_o`).
[^metadata]: Metadatos de geonode:izan_o en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_izan_o/datapackage.json`).
