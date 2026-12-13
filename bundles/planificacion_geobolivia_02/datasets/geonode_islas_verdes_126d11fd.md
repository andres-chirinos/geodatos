---
type: "Dataset"
title: "Islas Verdes - Ciudad de La Paz - 2022"
description: "La capa muestra la localización de las Islas Verdes Móviles para acopiar residuos reciclables en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/metadata.json"
    title: "Metadatos de geonode:islas_verdes_126d11fd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Islas Verdes - Ciudad de La Paz - 2022"
    alt_label:
      - "geonode:islas_verdes_126d11fd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4767
      sha256: "b0331f82cb5ffbbba315fb88491ed571d487b61e9a3d32274af5898fdb617027"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10594
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19727
      sha256: "bfe9dd49cd48c864f734364ffd4a8e60233a00a615d029892274376860933fa5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165741, -16.572236, -68.042013, -16.453366]
---

# Islas Verdes - Ciudad de La Paz - 2022

La capa muestra la localización de las Islas Verdes Móviles para acopiar residuos reciclables en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:islas_verdes_126d11fd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.165741, -16.572236, -68.042013, -16.453366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_islas_verdes_126d11fd`).
[^metadata]: Metadatos de geonode:islas_verdes_126d11fd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_islas_verdes_126d11fd/datapackage.json`).
