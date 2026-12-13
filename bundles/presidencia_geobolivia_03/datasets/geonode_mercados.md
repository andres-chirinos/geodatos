---
type: "Dataset"
title: "Mercados del Área Metropolitana"
description: "La capa muestra la ubicación de los mercados del Área Metropolitana de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mercados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mercados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/metadata.json"
    title: "Metadatos de geonode:mercados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mercados del Área Metropolitana"
    alt_label:
      - "geonode:mercados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mercados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mercados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12815
      sha256: "4ac8c1e858fe9032e0ea5ca23c7b1736bb78f5a88e132ef5404c50b159b05efa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mercados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38749
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mercados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24953
      sha256: "4e3983fd91ccbd62a1d6c70f8afaf1d38d31bbdbb588b8d6b83d2d85d64196b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.302044, -16.654679, -68.04861, -16.456727]
---

# Mercados del Área Metropolitana

La capa muestra la ubicación de los mercados del Área Metropolitana de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:mercados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mercados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mercados)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 131
- **Extensión WGS84:** `[-68.302044, -16.654679, -68.04861, -16.456727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mercados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mercados`).
[^metadata]: Metadatos de geonode:mercados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mercados/datapackage.json`).
