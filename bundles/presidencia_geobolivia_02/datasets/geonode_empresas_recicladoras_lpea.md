---
type: "Dataset"
title: "Empresas Recicladoras en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la distribución espacial de las principales empresas de reciclaje. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/metadata.json"
    title: "Metadatos de geonode:empresas_recicladoras_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Empresas Recicladoras en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:empresas_recicladoras_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5107
      sha256: "c9e628b6fb50991ea1cd64f79e997838077bb24d36cf373d79cbc6a450b85a79"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7959
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20309
      sha256: "8dc8b77f8c91aae555226721087abbd5132806ee1272e0b58d2696db60684414"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.227213, -16.578014, -68.115559, -16.463956]
---

# Empresas Recicladoras en las ciudades de La Paz y El Alto_ 2011

Este mapa representa la distribución espacial de las principales empresas de reciclaje. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:empresas_recicladoras_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.227213, -16.578014, -68.115559, -16.463956]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_empresas_recicladoras_lpea`).
[^metadata]: Metadatos de geonode:empresas_recicladoras_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas_recicladoras_lpea/datapackage.json`).
