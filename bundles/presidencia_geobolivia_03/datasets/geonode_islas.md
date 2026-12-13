---
type: "Dataset"
title: "Localización de Islas del Estado Plurinacional de Bolivia, 2016"
description: "El mapa nos muestra información sobre sobre las islas que son superficies de tierra firme mas o menos extenso que se encuentran totalmente rodeadas por agua, en este caso las superficies son pequeñas y e encuentran en pocos lugares de Bolivia, lo cual es un atractivo turístico muy importante para l…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_islas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_islas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/metadata.json"
    title: "Metadatos de geonode:islas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Islas del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:islas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_islas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_islas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 224198
      sha256: "63eecf4260878166734c2a65f78a6f9b6926ced6dfc407304b4a59e09b95106d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_islas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 591700
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_islas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82512
      sha256: "2b2bcf51b577b823b2cfe78da5b759b922a0fa779943d989eb73a7d1c8098e79"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.833659, -22.941068, -57.8771, -9.952523]
---

# Localización de Islas del Estado Plurinacional de Bolivia, 2016

El mapa nos muestra información sobre sobre las islas que son superficies de tierra firme mas o menos extenso que se encuentran totalmente rodeadas por agua, en este caso las superficies son pequeñas y e encuentran en pocos lugares de Bolivia, lo cual es un atractivo turístico muy importante para la región en que se encuentra esta formaciones, información actualizada por el Instituto Geografco Militar,  Servicio Nacional de Hidrografia Naval.

## Ficha técnica

- **Capa original:** `geonode:islas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_islas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_islas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 443
- **Extensión WGS84:** `[-69.833659, -22.941068, -57.8771, -9.952523]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_islas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_islas`).
[^metadata]: Metadatos de geonode:islas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas/datapackage.json`).
