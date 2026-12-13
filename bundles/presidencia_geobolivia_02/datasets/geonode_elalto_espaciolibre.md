---
type: "Dataset"
title: "Localización de espacios libres del Municipio El Alto 2015"
description: "La información geográfica muestra la ubicación y característica de los espacios libres del Municipio del El Alto a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/metadata.json"
    title: "Metadatos de geonode:elalto_espaciolibre en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de espacios libres del Municipio El Alto 2015"
    alt_label:
      - "geonode:elalto_espaciolibre"
      - "geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11527
      sha256: "d556bd85d02ce68bad75d2dad4544b58f95e5a4732f6cf3909cebe6f8abb7931"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27418
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20995
      sha256: "5bb32b84866ac8e036f7934392c9027c9b13c6e642ef0dfca226acd473d9fe99"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.23924, -16.569816, -68.147614, -16.525128]
---

# Localización de espacios libres del Municipio El Alto 2015

La información geográfica muestra la ubicación y característica de los espacios libres  del Municipio del El Alto a escala 1:1000, obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_espaciolibre`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.23924, -16.569816, -68.147614, -16.525128]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_elalto_espaciolibre`).
[^metadata]: Metadatos de geonode:elalto_espaciolibre en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_elalto_espaciolibre/datapackage.json`).
