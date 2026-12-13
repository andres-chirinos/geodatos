---
type: "Dataset"
title: "Áreas protegidas municipales, Bolivia (2012)"
description: "Información geoespacial de las zonas geográficas con valores de diversidad biológica y recursos culturales asociados, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal. Elaborado por el Servicio Nacional de Áreas Protegidas (…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/metadata.json"
    title: "Metadatos de geonode:ap_municipaleswgs84_2014_494de0cd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas protegidas municipales, Bolivia (2012)"
    alt_label:
      - "geonode:ap_municipaleswgs84_2014_494de0cd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 269366
      sha256: "e96d2293ee44442220ce88a306e72adff0ed9aaaf4b5a5ee65e9f7a4e0b4a17a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 566703
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50574
      sha256: "0caf1572c88313dafde2f24e9865470e57a99e590f09a8a72d2a3883e4028686"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.813627, -21.898384, -59.740255, -10.964265]
---

# Áreas protegidas municipales, Bolivia (2012)

Información geoespacial de las zonas geográficas con valores de diversidad biológica y recursos culturales asociados, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) con datos actualizados al año 2012 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:ap_municipaleswgs84_2014_494de0cd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.813627, -21.898384, -59.740255, -10.964265]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ap_municipaleswgs84_2014_494de0cd`).
[^metadata]: Metadatos de geonode:ap_municipaleswgs84_2014_494de0cd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ap_municipaleswgs84_2014_494de0cd/datapackage.json`).
