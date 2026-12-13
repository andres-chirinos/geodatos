---
type: "Dataset"
title: "Población caprina"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/metadata.json"
    title: "Metadatos de geonode:pob_caprinos_2c99d817 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población caprina"
    alt_label:
      - "geonode:pob_caprinos_2c99d817"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5104013
      sha256: "5ad6f042715ef62325cb81ffc3b71699a5c1555506cd1b47067cb23164c68bd7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15828273
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 896537
      sha256: "52bd1e0d645edf6401c0db63422baff1dd5ca7bacd3b04ff6356983a4c9233b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574867, -22.906565, -57.636926, -9.669644]
---

# Población caprina

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pob_caprinos_2c99d817`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 194
- **Extensión WGS84:** `[-69.574867, -22.906565, -57.636926, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_caprinos_2c99d817`).
[^metadata]: Metadatos de geonode:pob_caprinos_2c99d817 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_caprinos_2c99d817/datapackage.json`).
