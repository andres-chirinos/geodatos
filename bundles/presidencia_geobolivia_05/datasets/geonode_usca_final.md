---
type: "Dataset"
title: "Mapa de etnicidad y la tenencia de la tierra_ 2001"
description: "El mapa presenta una clasificación de unidades socioculturales básicas (comunidades rurales) en unidades socioculturales agregadas en base a la etnicidad y la tenencia de la tierra, acorde a la metodología detallada en la nota explicativa. El mapa fue creado por el Centro para el Desarrollo y el Me…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_usca_final"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_usca_final)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/metadata.json"
    title: "Metadatos de geonode:usca_final en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de etnicidad y la tenencia de la tierra_ 2001"
    alt_label:
      - "geonode:usca_final"
      - "geodatosbolivia_presidencia_geobolivia_geonode_usca_final"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_usca_final/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10024511
      sha256: "303bca99059b757d8718a4f6bc903f36c843373a598d42eadaf283ad899f00c6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_usca_final/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32602886
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_usca_final/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5163004
      sha256: "5c0855c372c822f151f16226c7f7e99f9199574fb34e398f1c56daeca623d02a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642887, -22.903357, -57.454568, -9.66996]
---

# Mapa de etnicidad y la tenencia de la tierra_ 2001

El mapa presenta una clasificación de unidades socioculturales básicas (comunidades rurales) en unidades socioculturales agregadas en base a la etnicidad y la tenencia de la tierra, acorde a la metodología detallada en la nota explicativa. El mapa fue creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:usca_final`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_usca_final`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_usca_final)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14426
- **Extensión WGS84:** `[-69.642887, -22.903357, -57.454568, -9.66996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_usca_final) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_usca_final`).
[^metadata]: Metadatos de geonode:usca_final en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_usca_final/datapackage.json`).
