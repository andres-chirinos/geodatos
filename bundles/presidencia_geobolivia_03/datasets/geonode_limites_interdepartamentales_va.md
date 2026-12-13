---
type: "Dataset"
title: "Límites Interdepartamentales Actualizados_ Bolivia 2020"
description: "El mapa muestra los límites interdepartamentales actualizados de una parte del territorio nacional, estos datos corresponden a: Beni con Santa Cruz, Cochabamba con Potosí, Cochabamba con Santa Cruz, Chuquisaca con Cochabamba, Chuquisaca con Potosi, Chuquisaca con Santa Cruz, La Paz con Oruro, Oruro…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/metadata.json"
    title: "Metadatos de geonode:limites_interdepartamentales_va en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites Interdepartamentales Actualizados_ Bolivia 2020"
    alt_label:
      - "geonode:limites_interdepartamentales_va"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 636869
      sha256: "341c99831a9024df0620a8609d621249199bfb5507f63b28a0146ff359fb7c31"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1242528
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81223
      sha256: "48263f8f5b2f2f783df19a17d4ad2134afda779e0343f7c6e8edffd41f4614dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.461646, -21.517323, -61.515744, -13.540057]
---

# Límites Interdepartamentales Actualizados_ Bolivia 2020

El mapa muestra los límites interdepartamentales actualizados de una parte del territorio nacional, estos datos corresponden a: Beni con Santa Cruz, Cochabamba con Potosí, Cochabamba con Santa Cruz, Chuquisaca con Cochabamba, Chuquisaca con Potosi, Chuquisaca con Santa Cruz, La Paz con Oruro, Oruro con Potosí, Tarija con Chuquisaca. Información proporcionada por el Viceministerio de Autonomías que es parte del Ministerio de la Presidencia en fecha julio 2020.

## Ficha técnica

- **Capa original:** `geonode:limites_interdepartamentales_va`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-67.461646, -21.517323, -61.515744, -13.540057]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_interdepartamentales_va`).
[^metadata]: Metadatos de geonode:limites_interdepartamentales_va en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_interdepartamentales_va/datapackage.json`).
