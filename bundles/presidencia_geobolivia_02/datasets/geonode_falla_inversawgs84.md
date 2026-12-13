---
type: "Dataset"
title: "Mapa de falla Inversa en el Municipio de La Paz"
description: "El mapa presenta información sobre la identificación de fallas inversas (un tipo de falla formada cuando el bloque de falla a lo largo del labio alto se desplaza en forma ascendente, a lo largo de una superficie de falla, respecto del labio bajo. Dicho movimiento puede producirse en zonas en las qu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/metadata.json"
    title: "Metadatos de geonode:falla_inversawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de falla Inversa en el Municipio de La Paz"
    alt_label:
      - "geonode:falla_inversawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5221
      sha256: "5bc16ab7ebe3f15b1f2c7bc500de3d3dffae90cdaa92957f4705edc688cd660f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6474
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18321
      sha256: "6f9fac350a77179a8feb83e6fe6e3ee26bf854b9e7c3eb8a27df8921ec07cfe5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.114335, -16.562565, -68.03347, -16.544216]
---

# Mapa de falla Inversa en el Municipio de La Paz

El mapa presenta información sobre la identificación de fallas inversas (un tipo de falla formada cuando el bloque de falla a lo largo del labio alto se desplaza en forma ascendente, a lo largo de una superficie de falla, respecto del labio bajo. Dicho movimiento puede producirse en zonas en las que la corteza terrestre se encuentra comprimida), en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:falla_inversawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.114335, -16.562565, -68.03347, -16.544216]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_falla_inversawgs84`).
[^metadata]: Metadatos de geonode:falla_inversawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_inversawgs84/datapackage.json`).
