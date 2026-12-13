---
type: "Dataset"
title: "Localización de museos del municipio de Santa Cruz de la Sierra 2017"
description: "El mapa localiza los principales museos de la ciudad de Santa Cruz de la Sierra, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_museos_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_museos_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/metadata.json"
    title: "Metadatos de geonode:museos_sc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de museos del municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "geonode:museos_sc"
      - "geodatosbolivia_presidencia_geobolivia_geonode_museos_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_museos_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4329
      sha256: "1f4912b1057ccebe153bafd627fa063c31adaeb1a6e363428f0df8d7663e4bea"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_museos_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3764
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_museos_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17526
      sha256: "349cb037e18f9471e97c779be6c9294ac06f951cedea6459f4695ee72755b7eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.183307, -17.80639, -63.179669, -17.77799]
---

# Localización de museos del municipio de Santa Cruz de la Sierra 2017

El mapa localiza los principales museos de la ciudad de Santa Cruz de la Sierra, información obtenida de la página web del  Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017.

## Ficha técnica

- **Capa original:** `geonode:museos_sc`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_museos_sc`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_museos_sc)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.183307, -17.80639, -63.179669, -17.77799]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_museos_sc) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_museos_sc`).
[^metadata]: Metadatos de geonode:museos_sc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_museos_sc/datapackage.json`).
