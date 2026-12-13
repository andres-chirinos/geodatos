---
type: "Dataset"
title: "Localización geográfica de juzgados, 2016"
description: "Este mapa muestra la ubicación de Juzgados a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/metadata.json"
    title: "Metadatos de geonode:magistratura_juzgados_032016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización geográfica de juzgados, 2016"
    alt_label:
      - "geonode:magistratura_juzgados_032016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30795
      sha256: "df8f2e73a1764c1b3591af6b6999f67d141a7d4162fd22851144ac9c2c2f0ac9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 421019
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29574
      sha256: "e9cecfec8bc7ba6aea4ff0da191bf54063f6920dcb034c4e138c96b72f9d9f75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252602, -22.73604, -57.802162, -10.814538]
---

# Localización geográfica de juzgados, 2016

Este mapa muestra la ubicación de Juzgados a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016.

## Ficha técnica

- **Capa original:** `geonode:magistratura_juzgados_032016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 901
- **Extensión WGS84:** `[-69.252602, -22.73604, -57.802162, -10.814538]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_magistratura_juzgados_032016`).
[^metadata]: Metadatos de geonode:magistratura_juzgados_032016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_magistratura_juzgados_032016/datapackage.json`).
