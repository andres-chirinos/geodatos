---
type: "Dataset"
title: "provincia"
description: "Capa vectorial geonode:provincia de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provincia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/metadata.json"
    title: "Metadatos de geonode:provincia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "provincia"
    alt_label:
      - "geonode:provincia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_provincia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5418243
      sha256: "75f1a96d60c156d1c41f1b5d68eba98ec724de30c23fd07fef0f04c6ef681c54"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16606203
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_provincia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 839883
      sha256: "2668c16c27322a7d1fd4a0914f780ea0a896afe5b35f3d0805d46fb1ae7b9951"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# provincia

Capa vectorial geonode:provincia de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:provincia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_provincia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_provincia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_provincia`).
[^metadata]: Metadatos de geonode:provincia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_provincia/datapackage.json`).
