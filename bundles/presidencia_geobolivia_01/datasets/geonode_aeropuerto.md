---
type: "Dataset"
title: "Mapa de los Aeropuertos en Sudamérica COSIPLAN_ 2015"
description: "Puntos que representan la ubicación geográfica de aeropuertos. Contiene aeropuertos nacionales e internacionales y entre otras informaciones se puede encontrar: nombre, uso/función, condiciòn operacional, tipo de tráfico permitido, propiedad de la infraestructura."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/metadata.json"
    title: "Metadatos de geonode:aeropuerto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de los Aeropuertos en Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:aeropuerto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57463
      sha256: "c8fad3098b993dfcf8b309b3a37c182de1d33ead62f1a56a15d6b9849dd40efa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 326857
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59638
      sha256: "0a2f3d760a6f2dd703180501748b30a0550aa60acc37d36d55a91d8b4325ab5c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.953056, -54.931111, -32.42, 12.35]
---

# Mapa de los Aeropuertos en Sudamérica COSIPLAN_ 2015

Puntos que representan la ubicación geográfica de aeropuertos. Contiene aeropuertos nacionales e internacionales y entre otras informaciones se puede encontrar: nombre, uso/función, condiciòn operacional, tipo de tráfico permitido, propiedad de la infraestructura.

## Ficha técnica

- **Capa original:** `geonode:aeropuerto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 976
- **Extensión WGS84:** `[-90.953056, -54.931111, -32.42, 12.35]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aeropuerto`).
[^metadata]: Metadatos de geonode:aeropuerto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aeropuerto/datapackage.json`).
