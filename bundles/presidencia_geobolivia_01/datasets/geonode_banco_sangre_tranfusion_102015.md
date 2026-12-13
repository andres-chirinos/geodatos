---
type: "Dataset"
title: "Bancos de sangre y servicios de transfusión, 2016"
description: "Este mapa muestra la ubicación de los bancos de sangres y servicios de transfusión sanguínea a nivel nacional, se describe el nombre del recinto, la tipología y el sistema al que pertenece. Elaborado por el Ministerio Salud, con datos actualizados a febrero de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/metadata.json"
    title: "Metadatos de geonode:banco_sangre_tranfusion_102015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bancos de sangre y servicios de transfusión, 2016"
    alt_label:
      - "geonode:banco_sangre_tranfusion_102015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9865
      sha256: "b2aa869f3eab61c09e71be560565013872d60297dd91a06c94a4e525e3dcd1e5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31068
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24027
      sha256: "670a1c065e361b64d89c103f23e348a1a51d6baa18eaccf2c9e312ba81e878d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.767247, -22.732312, -62.614477, -11.004826]
---

# Bancos de sangre y servicios de transfusión, 2016

Este mapa muestra la ubicación de los bancos de sangres y servicios de transfusión sanguínea a nivel nacional, se describe el nombre del recinto, la tipología y el sistema al que pertenece. Elaborado por el Ministerio Salud, con datos actualizados a febrero de 2016.

## Ficha técnica

- **Capa original:** `geonode:banco_sangre_tranfusion_102015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.767247, -22.732312, -62.614477, -11.004826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_banco_sangre_tranfusion_102015`).
[^metadata]: Metadatos de geonode:banco_sangre_tranfusion_102015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_banco_sangre_tranfusion_102015/datapackage.json`).
