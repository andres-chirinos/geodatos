---
type: "Dataset"
title: "Plan de Uso del Suelo por Categorías de Uso Departamento del Beni_ Bolivia 2019"
description: "El mapa muestra el Plan de Uso del Suelo (PLUS) por categorías de Uso del departamento del Beni que son 6: Tierras de Uso Forestal (14.44%), Tierras de Uso Agrosilvopastoril (4.17%), Tierras de Uso Agropecuario (39.79%), Tierras de uso Restringido (9.71%), Áreas Naturales Protegidas (30.22%) y Cuer…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/metadata.json"
    title: "Metadatos de geonode:plus_categoria_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Uso del Suelo por Categorías de Uso Departamento del Beni_ Bolivia 2019"
    alt_label:
      - "geonode:plus_categoria_beni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3938389
      sha256: "e1706e71ffc1167d68257f3581ea351ea787f6b36af33d3b3347de597734a937"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7748070
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 999432
      sha256: "9443207cb1bc867b256fe2ad442669038f62eb8041bc86f0337a003194df8bae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.563893, -17.166834, -61.515785, -10.380618]
---

# Plan de Uso del Suelo por Categorías de Uso Departamento del Beni_ Bolivia 2019

El mapa muestra el Plan de Uso del Suelo (PLUS) por categorías de Uso del departamento del Beni que son 6: Tierras de Uso Forestal (14.44%), Tierras de Uso Agrosilvopastoril (4.17%), Tierras de Uso Agropecuario (39.79%), Tierras de uso Restringido (9.71%), Áreas Naturales Protegidas (30.22%) y Cuerpos de Agua (1.66%). El Plan de Uso de Suelo es un instrumento técnico normativo del ordenamiento territorial que delimita espacios geográficos y asigna uso al suelo, tiene como objetivo el manejo y uso sostenible de los recursos naturales. información obtenida del Viceministerio de Tierra a octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:plus_categoria_beni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.563893, -17.166834, -61.515785, -10.380618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plus_categoria_beni`).
[^metadata]: Metadatos de geonode:plus_categoria_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plus_categoria_beni/datapackage.json`).
