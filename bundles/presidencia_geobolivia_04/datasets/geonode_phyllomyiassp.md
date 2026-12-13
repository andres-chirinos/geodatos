---
type: "Dataset"
title: "phyllomyiassp"
description: "Capa vectorial geonode:phyllomyiassp de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/metadata.json"
    title: "Metadatos de geonode:phyllomyiassp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phyllomyiassp"
    alt_label:
      - "geonode:phyllomyiassp"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10920
      sha256: "d1df910b13c6264dfca048fdf7033ef93417f68c1177cbc9dc71dde35d22e762"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 211118
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30423
      sha256: "4f481851207fd47f9af520eeb2b8e16db93826427a5708150144dd83f6087797"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.158328, -16.108331, -66.608327, -13.758331]
---

# phyllomyiassp

Capa vectorial geonode:phyllomyiassp de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phyllomyiassp`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 204
- **Extensión WGS84:** `[-69.158328, -16.108331, -66.608327, -13.758331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phyllomyiassp`).
[^metadata]: Metadatos de geonode:phyllomyiassp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phyllomyiassp/datapackage.json`).
