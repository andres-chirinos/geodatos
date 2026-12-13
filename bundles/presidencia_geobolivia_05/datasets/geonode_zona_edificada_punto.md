---
type: "Dataset"
title: "Mapas de Zonas Edificadas Sudamérica COSIPLAN_ 2015"
description: "Puntos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones y que posee alguna función administrativa o de gobierno."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/metadata.json"
    title: "Metadatos de geonode:zona_edificada_punto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapas de Zonas Edificadas Sudamérica COSIPLAN_ 2015"
    alt_label:
      - "geonode:zona_edificada_punto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 602312
      sha256: "fe4cd1ac3f8d4cc80199941f4109f56dfb169983bf57b49a7a08e3922d8f4d6a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3956858
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 195456
      sha256: "9b5b08bb9d009dea1ab777108e6b5c77a6bff9bf36495f4822b371a88632f87b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.96162, -54.93509, -32.426817, 11.947491]
---

# Mapas de Zonas Edificadas Sudamérica COSIPLAN_ 2015

Puntos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones y que posee alguna función administrativa o de gobierno.

## Ficha técnica

- **Capa original:** `geonode:zona_edificada_punto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9204
- **Extensión WGS84:** `[-90.96162, -54.93509, -32.426817, 11.947491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zona_edificada_punto`).
[^metadata]: Metadatos de geonode:zona_edificada_punto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zona_edificada_punto/datapackage.json`).
