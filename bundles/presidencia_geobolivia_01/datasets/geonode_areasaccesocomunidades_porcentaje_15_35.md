---
type: "Dataset"
title: "Mapa de porcentaje de poblacion entre 15 a 35 años, Bolivia 2012"
description: "Este mapa representa la distribución geográfica dela población entre 15 a 35 años donde se puede observar que la población no se distribuye de manera equitativa o equilibrada, por el contrario, es de manera irregular. Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunid…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/metadata.json"
    title: "Metadatos de geonode:areasaccesocomunidades_porcentaje_15_35 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de porcentaje de poblacion entre 15 a 35 años, Bolivia 2012"
    alt_label:
      - "geonode:areasaccesocomunidades_porcentaje_15_35"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10417786
      sha256: "2cddbfcf44f9bdf09e1c6dadc739dbf3dbae5944e59289cc6866ef9299294808"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47614191
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5112801
      sha256: "78233c59acefd006fac3a6d528304d7e36d7fedb6ae79db370f3b15b8e4b7160"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642887, -22.903357, -57.454568, -9.66996]
---

# Mapa de porcentaje de poblacion entre 15 a 35 años, Bolivia 2012

Este mapa representa la distribución geográfica dela población entre 15 a 35 años donde se puede observar que la población no se distribuye de manera equitativa o equilibrada, por el contrario, es de manera irregular. Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesibilidad según Boillat, 2012.

## Ficha técnica

- **Capa original:** `geonode:areasaccesocomunidades_porcentaje_15_35`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13856
- **Extensión WGS84:** `[-69.642887, -22.903357, -57.454568, -9.66996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasaccesocomunidades_porcentaje_15_35`).
[^metadata]: Metadatos de geonode:areasaccesocomunidades_porcentaje_15_35 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasaccesocomunidades_porcentaje_15_35/datapackage.json`).
