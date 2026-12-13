---
type: "Dataset"
title: "Zonas Edificadas Sudamérica COSIPLAN (2015)"
description: "Puntos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones y que posee alguna función administrativa o de gobierno."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/metadata.json"
    title: "Metadatos de geonode:zona_edificada_punto_5c20bb11 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Edificadas Sudamérica COSIPLAN (2015)"
    alt_label:
      - "geonode:zona_edificada_punto_5c20bb11"
      - "geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 557294
      sha256: "478a6b3bc190b34716b343ba1903711a238938a79b8f64f468eabb78e7744b31"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4103015
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 195456
      sha256: "9b5b08bb9d009dea1ab777108e6b5c77a6bff9bf36495f4822b371a88632f87b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.96162, -54.93509, -32.426817, 11.947491]
---

# Zonas Edificadas Sudamérica COSIPLAN (2015)

Puntos que representan la ubicación y extensión geográfica de áreas que contienen concentración de construcciones y que posee alguna función administrativa o de gobierno.

## Ficha técnica

- **Capa original:** `geonode:zona_edificada_punto_5c20bb11`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9204
- **Extensión WGS84:** `[-90.96162, -54.93509, -32.426817, 11.947491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zona_edificada_punto_5c20bb11`).
[^metadata]: Metadatos de geonode:zona_edificada_punto_5c20bb11 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zona_edificada_punto_5c20bb11/datapackage.json`).
