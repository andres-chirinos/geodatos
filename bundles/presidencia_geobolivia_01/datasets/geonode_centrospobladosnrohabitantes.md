---
type: "Dataset"
title: "Mapa de centros poblados segun numero de habitantes_Bolivia 2002"
description: "El mapa presenta la distribución geográfica de los centros poblados según el numero de habitantes, la información empleada tuvo como fuente, datos del INE que fue ordenada de mayor a menor, una categoría que va desde >400000 hab. hasta 1999-250 habitantes y así poder identificar grupos poblacionale…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/metadata.json"
    title: "Metadatos de geonode:centrospobladosnrohabitantes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de centros poblados segun numero de habitantes_Bolivia 2002"
    alt_label:
      - "geonode:centrospobladosnrohabitantes"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31512
      sha256: "c6b9596ef2478cb5eb0cc88494b6efb55a48bf2d30340f9a25610b5e0b75470a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 180656
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46724
      sha256: "339be0d334941bda4dcd37b5a5d4f190633cddd9d96cfef714f9b1e38eef8cc7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.562523, -22.882726, -57.71932, -9.698645]
---

# Mapa de centros poblados segun numero de habitantes_Bolivia 2002

El mapa presenta la distribución geográfica de los centros poblados según el numero de habitantes, la información empleada tuvo como fuente, datos del INE que fue ordenada de mayor a menor, una categoría que va desde >400000 hab. hasta 1999-250 habitantes y así poder identificar grupos poblacionales que tengan relación con ciertas categorías utilizadas para determinar el tipo asentamiento humano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:centrospobladosnrohabitantes`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 418
- **Extensión WGS84:** `[-69.562523, -22.882726, -57.71932, -9.698645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centrospobladosnrohabitantes`).
[^metadata]: Metadatos de geonode:centrospobladosnrohabitantes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centrospobladosnrohabitantes/datapackage.json`).
