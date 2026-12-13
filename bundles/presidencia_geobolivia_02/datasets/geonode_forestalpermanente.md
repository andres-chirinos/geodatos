---
type: "Dataset"
title: "Mapa de tierras de produccion forestal permanente en Bolivia 2001"
description: "Este mapa muestra las tierras de producción forestal permanente en Bolivia, aquellas que por sus características poseen dicha capacidad actual o potencial de uso mayor, sean fiscales o privadas. Aprobado mediante DS 26075 de febrero del 2001, define 41.235.487 hectáreas como espacios aptos para el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/metadata.json"
    title: "Metadatos de geonode:forestalpermanente en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de tierras de produccion forestal permanente en Bolivia 2001"
    alt_label:
      - "geonode:forestalpermanente"
      - "geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1402668
      sha256: "faa11f2211ce47a7d1c5cff7d764b749cd761fa2cea08ad560c84211042fc63c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2833043
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 292641
      sha256: "adea9693e036bce314b7962e7cacab5ebdad070c225ae01fc0306b28283f36a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.503261, -22.706731, -57.425812, -9.65079]
---

# Mapa de tierras de produccion forestal permanente en Bolivia 2001

Este mapa muestra las tierras de producción forestal permanente en Bolivia, aquellas que por sus características poseen dicha capacidad actual o potencial de uso mayor, sean fiscales o privadas. Aprobado mediante DS 26075 de febrero del 2001, define 41.235.487 hectáreas como espacios aptos para el uso forestal productivo por su capacidad de uso mayor, espacio que representa 48% del total del territorio nacional.

## Ficha técnica

- **Capa original:** `geonode:forestalpermanente`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 154
- **Extensión WGS84:** `[-69.503261, -22.706731, -57.425812, -9.65079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_forestalpermanente`).
[^metadata]: Metadatos de geonode:forestalpermanente en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_forestalpermanente/datapackage.json`).
