---
type: "Dataset"
title: "Mapa de Cobertura de Alcantarillado Sanitario en la ciudad de La Paz, del Municipio de La Paz"
description: "El mapa presenta información de la cobertura de alcantarillado sanitario en la ciudad de La Paz llega a casi nueve de cada diez viviendas en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/metadata.json"
    title: "Metadatos de geonode:cobertura_de_alcantarilladowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Cobertura de Alcantarillado Sanitario en la ciudad de La Paz, del Municipio de La Paz"
    alt_label:
      - "geonode:cobertura_de_alcantarilladowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3339543
      sha256: "a93f29570870663462e666a2efaeac1e993fac957f2c304125a3bfb6482546aa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21033513
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1434198
      sha256: "fd0efbb9b38f3da4061626258173c74c563f3dc5c4da2898adfd3b138775822a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.172694, -16.573656, -68.032093, -16.445391]
---

# Mapa de Cobertura de Alcantarillado Sanitario en la ciudad de La Paz, del Municipio de La Paz

El mapa presenta información de la cobertura de alcantarillado sanitario en la ciudad de La Paz llega a casi nueve de cada diez viviendas en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:cobertura_de_alcantarilladowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46898
- **Extensión WGS84:** `[-68.172694, -16.573656, -68.032093, -16.445391]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cobertura_de_alcantarilladowgs84`).
[^metadata]: Metadatos de geonode:cobertura_de_alcantarilladowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cobertura_de_alcantarilladowgs84/datapackage.json`).
