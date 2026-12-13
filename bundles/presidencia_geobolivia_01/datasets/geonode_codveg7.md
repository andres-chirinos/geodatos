---
type: "Dataset"
title: "Mapa de Unidades de Vegetación de Bolivia_ 2002"
description: "El presente mapa identifica las zonas de vegetación tomando en cuenta para la descripción de sus características la utilización del método de clasificación internacional y cartográfica de la vegetación (UNESCO, 1973), para la definición de los tipos de vegetación se han considerado la clase y subcl…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_codveg7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_codveg7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/metadata.json"
    title: "Metadatos de geonode:codveg7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Unidades de Vegetación de Bolivia_ 2002"
    alt_label:
      - "geonode:codveg7"
      - "geodatosbolivia_presidencia_geobolivia_geonode_codveg7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_codveg7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12451972
      sha256: "8839aa3506a01e4198a38a729e18d59a09b6abe12899030b9429769be81b476e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_codveg7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24389316
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_codveg7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4155975
      sha256: "8b39c7f7e6f160f4d928631d7bf9e1468d32bf0ae318e4739c847fe24ac4641d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de Unidades de Vegetación de Bolivia_ 2002

El presente mapa identifica las zonas de vegetación tomando en cuenta para la descripción de sus características la utilización del método de clasificación internacional y cartográfica de la vegetación (UNESCO, 1973), para la definición de los tipos de vegetación se han considerado la clase y subclase de vegetación. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000. El siguiente mapa identifica las zonas de vegetación de Bolivia mas importantes, también nos muestra los tipos de zonas de vegetación existentes en Bolivia.

## Ficha técnica

- **Capa original:** `geonode:codveg7`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_codveg7`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_codveg7)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_codveg7) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_codveg7`).
[^metadata]: Metadatos de geonode:codveg7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_codveg7/datapackage.json`).
