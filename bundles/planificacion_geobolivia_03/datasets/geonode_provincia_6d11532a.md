---
type: "Dataset"
title: "Provincia"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/metadata.json"
    title: "Metadatos de geonode:provincia_6d11532a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Provincia"
    alt_label:
      - "geonode:provincia_6d11532a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5418625
      sha256: "3641df8e73803565849358d57abfda4da38f2e422d0fa61b3fd5174388143f71"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16607805
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 839883
      sha256: "2668c16c27322a7d1fd4a0914f780ea0a896afe5b35f3d0805d46fb1ae7b9951"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Provincia

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:provincia_6d11532a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_provincia_6d11532a`).
[^metadata]: Metadatos de geonode:provincia_6d11532a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_provincia_6d11532a/datapackage.json`).
