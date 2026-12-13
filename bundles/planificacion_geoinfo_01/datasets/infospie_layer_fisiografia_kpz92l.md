---
type: "Dataset"
title: "Fisiografía"
description: "El mapa presenta la distribución de unidades fisiográficas en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/metadata.json"
    title: "Metadatos de infospie:layer_fisiografia_kpz92l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fisiografía"
    alt_label:
      - "infospie:layer_fisiografia_kpz92l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15496199
      sha256: "ef6432631adebe54ba6c8780d0979f9110b45846b3a84e3cdc257c7b17aec8de"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55042486
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5739117
      sha256: "587e18f57cb1913fca4be471d01fe622904b44acaa9e464b15175c3c1832c703"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Fisiografía

El mapa presenta la distribución de unidades fisiográficas en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_fisiografia_kpz92l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2705
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_fisiografia_kpz92l`).
[^metadata]: Metadatos de infospie:layer_fisiografia_kpz92l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_fisiografia_kpz92l/datapackage.json`).
