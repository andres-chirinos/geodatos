---
type: "Dataset"
title: "Plan de Gestión Integral del Bosque y Tierra Bolivia - ABT, 2016"
description: "La capa contiene el área donde se ha aprobado un Plan de Gestion Integral del Bosque y Tierra como un instrumento de planificación para la gestión integral de bosques y tierra en un territorio determinado consistente en la zonificaciòn del espacio territorial y la programación ordenada."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/metadata.json"
    title: "Metadatos de geonode:pgibt_072016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Gestión Integral del Bosque y Tierra Bolivia - ABT, 2016"
    alt_label:
      - "geonode:pgibt_072016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 572712
      sha256: "4be395bcd13261c9800a9543c0ec99141649334a7a508ddc3a5ab9d8edfc01f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1159100
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56791
      sha256: "10f9ac229ad46f1fc871dbcf1e48409e6df856b6b7aac0e60eabfd7f546e2625"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.35486, -21.647163, -60.308915, -10.554919]
---

# Plan de Gestión Integral del Bosque y Tierra Bolivia - ABT, 2016

La capa contiene el área donde se ha aprobado un Plan de Gestion Integral del Bosque y Tierra como un instrumento de planificación para la gestión integral de bosques y tierra en un territorio determinado consistente en la zonificaciòn del espacio territorial y la programación ordenada.

## Ficha técnica

- **Capa original:** `geonode:pgibt_072016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-69.35486, -21.647163, -60.308915, -10.554919]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pgibt_072016`).
[^metadata]: Metadatos de geonode:pgibt_072016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pgibt_072016/datapackage.json`).
