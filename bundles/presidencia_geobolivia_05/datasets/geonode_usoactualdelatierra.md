---
type: "Dataset"
title: "Uso actual de la tierra Bolivia_ 2002"
description: "Información geográfica del uso actual de la tierra a nivel de Bolivia fue elaborado a partir de la información generada por los proyectos de ordenamiento territorial a nivel departamental. Esta información ha sido complementada y enriquecida con el uso de imágenes de satélite Landsat. Elaborado por…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/metadata.json"
    title: "Metadatos de geonode:usoactualdelatierra en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso actual de la tierra Bolivia_ 2002"
    alt_label:
      - "geonode:usoactualdelatierra"
      - "geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17381867
      sha256: "30dae9cc531757811bc95c4e8d36bf2bf994ac6e21a23b18a4b9d1cc1f2d5ba8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34087320
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5348545
      sha256: "4d36aec37275ec01b5ca85bff845728d512069469093b2a09fcc5c86dcb08ed1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.908269, -57.452062, -9.654608]
---

# Uso actual de la tierra Bolivia_ 2002

Información geográfica del uso actual de la tierra a nivel de Bolivia fue elaborado a partir de la información generada por los proyectos de ordenamiento territorial a nivel departamental. Esta información ha sido complementada y enriquecida con el uso de imágenes de satélite Landsat. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2003 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:usoactualdelatierra`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-69.640508, -22.908269, -57.452062, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_usoactualdelatierra`).
[^metadata]: Metadatos de geonode:usoactualdelatierra en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usoactualdelatierra/datapackage.json`).
