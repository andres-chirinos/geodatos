---
type: "Dataset"
title: "Centros Religiosos OpenStreetMap"
description: "Esta capa obtenida de la plataforma OpenStreetMap, presenta los centros religiosos, iglesias, templos entre otros dentro de sus distintas categorías a nivel nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/metadata.json"
    title: "Metadatos de geonode:gis_osm_pofw_free_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Religiosos OpenStreetMap"
    alt_label:
      - "geonode:gis_osm_pofw_free_1"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 103040
      sha256: "d596baf2de6bdf2fb7395a94ea9509c3eb3f8bff7235ef17500944ebf7b1c25f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 454321
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48288
      sha256: "399f5ba5c9ece1b56444ef6c9df254c83099e20a155f70380df74bae613c5444"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.557386, -22.737991, -57.71094, -10.537141]
---

# Centros Religiosos OpenStreetMap

Esta capa obtenida de la plataforma OpenStreetMap, presenta los centros religiosos, iglesias, templos entre otros dentro de sus distintas categorías a nivel nacional.

## Ficha técnica

- **Capa original:** `geonode:gis_osm_pofw_free_1`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1752
- **Extensión WGS84:** `[-69.557386, -22.737991, -57.71094, -10.537141]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gis_osm_pofw_free_1`).
[^metadata]: Metadatos de geonode:gis_osm_pofw_free_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gis_osm_pofw_free_1/datapackage.json`).
