---
type: "Dataset"
title: "Provincias geo"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/metadata.json"
    title: "Metadatos de geonode:provincias_geo_b02f6e64 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Provincias geo"
    alt_label:
      - "geonode:provincias_geo_b02f6e64"
      - "geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4064235
      sha256: "5490f0c7809deae7e479bb93d7d41b1469264b1d167d65bccaba917aebd14b5e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13049912
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 744474
      sha256: "335547173a98ff34f8bc667922e1626dbeb2e4da5a96d77e6b82fec6705f8c6b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Provincias geo

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:provincias_geo_b02f6e64`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincias_geo_b02f6e64`).
[^metadata]: Metadatos de geonode:provincias_geo_b02f6e64 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincias_geo_b02f6e64/datapackage.json`).
