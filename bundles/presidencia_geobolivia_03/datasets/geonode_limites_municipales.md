---
type: "Dataset"
title: "Mapa de limites municipales de Bolivia"
description: "El mapa presenta información sobre los limites municipales, mostrando la division politica que existe en cada uno de sus departamentos, mustra los limites municipales de todo el Estado Plurinaciona de Bolivia y los limites que existen entre ellos, dicha informacion fue publicada por la Unidad Técni…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/metadata.json"
    title: "Metadatos de geonode:limites_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de limites municipales de Bolivia"
    alt_label:
      - "geonode:limites_municipales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9556439
      sha256: "a043618497e4096569d558a1c2bc5a3c68e05275a5e1d1f0e183f6a1570cdf49"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24674107
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2054228
      sha256: "4d0186be64899923453adb5beaaaea6cc38456046472c31f5098df5359107e58"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Mapa de limites municipales de Bolivia

El mapa presenta información sobre los limites municipales, mostrando la division politica que existe en cada uno de sus departamentos, mustra los limites municipales de todo el Estado Plurinaciona de Bolivia  y los limites que existen entre ellos, dicha informacion fue publicada por la Unidad Técnica Nacional de Información de la Tierra (SUNIT).

## Ficha técnica

- **Capa original:** `geonode:limites_municipales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 329
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_municipales`).
[^metadata]: Metadatos de geonode:limites_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_municipales/datapackage.json`).
