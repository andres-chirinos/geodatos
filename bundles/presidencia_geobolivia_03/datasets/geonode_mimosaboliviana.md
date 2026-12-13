---
type: "Dataset"
title: "mimosaboliviana"
description: "Capa vectorial geonode:mimosaboliviana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/metadata.json"
    title: "Metadatos de geonode:mimosaboliviana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mimosaboliviana"
    alt_label:
      - "geonode:mimosaboliviana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50917
      sha256: "fe349275d80971c4bb00e736af87bee8717e74c3fb82a86a6d0c918c2a55efeb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1280036
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73439
      sha256: "d04ecd4f2bedfa4721184f139c9575672342b33519c7ce48d1c863ab6c3fd0ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.949994, -18.199998, -63.458327, -13.758331]
---

# mimosaboliviana

Capa vectorial geonode:mimosaboliviana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mimosaboliviana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1504
- **Extensión WGS84:** `[-69.949994, -18.199998, -63.458327, -13.758331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosaboliviana`).
[^metadata]: Metadatos de geonode:mimosaboliviana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosaboliviana/datapackage.json`).
