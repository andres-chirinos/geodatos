---
type: "Dataset"
title: "Geología"
description: "El mapa presenta la distribución de unidades geológicas clasificadas por periodo en el territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/metadata.json"
    title: "Metadatos de infospie:layer_geologia_2yhgi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Geología"
    alt_label:
      - "infospie:layer_geologia_2yhgi"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3386746
      sha256: "ce5c6576abb130dd00cc27789d41214de9f372dc2f2263ab335c18a0f2f72b8e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12063287
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1674832
      sha256: "ed62924f11ceb5b0e438c34400bd61606ea625b0efde911f29ae1d721a46274b"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64219, -22.903459, -57.446252, -9.668759]
---

# Geología

El mapa presenta la distribución de unidades geológicas clasificadas por periodo en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_geologia_2yhgi`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2509
- **Extensión WGS84:** `[-69.64219, -22.903459, -57.446252, -9.668759]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_geologia_2yhgi`).
[^metadata]: Metadatos de infospie:layer_geologia_2yhgi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_geologia_2yhgi/datapackage.json`).
