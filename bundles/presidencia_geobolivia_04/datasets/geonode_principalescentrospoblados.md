---
type: "Dataset"
title: "Mapa de los principales centros poblados en Bolivia_ 2002"
description: "El presente mapa muestra la distribución geográfica de las principales centros poblados en el territorio boliviano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2012 a escala 1:1000000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/metadata.json"
    title: "Metadatos de geonode:principalescentrospoblados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de los principales centros poblados en Bolivia_ 2002"
    alt_label:
      - "geonode:principalescentrospoblados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31492
      sha256: "21a166d8e4ce03869c0284c7f48c52f27b66bb5e179eae409cb23e9b105d3a64"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 178984
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46724
      sha256: "339be0d334941bda4dcd37b5a5d4f190633cddd9d96cfef714f9b1e38eef8cc7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.562523, -22.882726, -57.71932, -9.698645]
---

# Mapa de los principales centros poblados en Bolivia_ 2002

El presente mapa muestra la distribución geográfica de las principales centros poblados en el territorio boliviano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2012 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:principalescentrospoblados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 418
- **Extensión WGS84:** `[-69.562523, -22.882726, -57.71932, -9.698645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_principalescentrospoblados`).
[^metadata]: Metadatos de geonode:principalescentrospoblados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_principalescentrospoblados/datapackage.json`).
