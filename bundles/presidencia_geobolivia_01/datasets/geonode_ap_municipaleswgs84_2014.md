---
type: "Dataset"
title: "Mapa de áreas protegidas municipales_ Bolivia 2012"
description: "Este mapa identifica zonas geográficas con valores de diversidad biológica y recursos culturales asociados, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) co…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/metadata.json"
    title: "Metadatos de geonode:ap_municipaleswgs84_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas municipales_ Bolivia 2012"
    alt_label:
      - "geonode:ap_municipaleswgs84_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 272362
      sha256: "56ff18f0d4bec1daf0a91e9846563f2644d462f0df93b1e85266d73e05a8abb4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 565304
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50565
      sha256: "2757a21eea07f0aa74a08e4c7f7fef881c738675928a2da04884c012cc068acc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.813627, -21.898384, -59.740255, -10.964265]
---

# Mapa de áreas protegidas municipales_ Bolivia 2012

Este mapa identifica zonas geográficas con valores de diversidad biológica y recursos culturales asociados, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) con datos actualizados al año 2012 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:ap_municipaleswgs84_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.813627, -21.898384, -59.740255, -10.964265]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_municipaleswgs84_2014`).
[^metadata]: Metadatos de geonode:ap_municipaleswgs84_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_municipaleswgs84_2014/datapackage.json`).
