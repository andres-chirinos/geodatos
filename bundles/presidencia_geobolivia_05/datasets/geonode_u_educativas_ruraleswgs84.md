---
type: "Dataset"
title: "Unidades Educativas en el Área Rural del Municipio de La Paz"
description: "Información geográfica de la distribución y localización de las unidades educativas en el áreas rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/metadata.json"
    title: "Metadatos de geonode:u_educativas_ruraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Educativas en el Área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:u_educativas_ruraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5174
      sha256: "653eba7b36b9494445de03ac35e92b9de566b1b50c693d7e3447de50bf402064"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7687
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22212
      sha256: "08a68caed82ddb3e74a91c6fa27220f7ab8066774cd490f205b340a2e6d1cbbe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.141185, -16.456912, -67.424323, -15.656252]
---

# Unidades Educativas en el Área Rural del Municipio de La Paz

Información geográfica de la distribución y localización de las unidades educativas en el áreas rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:u_educativas_ruraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.141185, -16.456912, -67.424323, -15.656252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_u_educativas_ruraleswgs84`).
[^metadata]: Metadatos de geonode:u_educativas_ruraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_u_educativas_ruraleswgs84/datapackage.json`).
