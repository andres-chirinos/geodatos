---
type: "Dataset"
title: "Pozos: Mi agua"
description: "El mapa presenta información sobre el proyecto \"Pozos:Mi agua\" y su localización en todo el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/metadata.json"
    title: "Metadatos de infospie:layer_pozos_mi_agua_5gh3w en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos: Mi agua"
    alt_label:
      - "infospie:layer_pozos_mi_agua_5gh3w"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179569
      sha256: "75e4d25fd4ba89f2e8942af69f15e5251a11add5324d89816f9721ce148fe30c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1051281
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144828
      sha256: "c30db14ab4be4069b35c327effa1821f22e3bb2d23f4373cacd96294b2f55a4c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567145, -22.732426, -57.794848, -9.884846]
---

# Pozos: Mi agua

El mapa presenta información sobre el proyecto "Pozos:Mi agua" y su localización en todo el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_pozos_mi_agua_5gh3w`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2810
- **Extensión WGS84:** `[-69.567145, -22.732426, -57.794848, -9.884846]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_agua_5gh3w`).
[^metadata]: Metadatos de infospie:layer_pozos_mi_agua_5gh3w en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_agua_5gh3w/datapackage.json`).
