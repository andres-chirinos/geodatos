---
type: "Dataset"
title: "Pozos: Mi riego"
description: "El mapa presenta información sobre el proyecto \"Pozos: Riego \" y su distribución en territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/metadata.json"
    title: "Metadatos de infospie:layer_pozos_mi_riego_cqpkrf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos: Mi riego"
    alt_label:
      - "infospie:layer_pozos_mi_riego_cqpkrf"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27909
      sha256: "750379d4a2c050305a36280331f68e0ab0ce2424974c843b3b683725748e7e5d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 118903
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31683
      sha256: "aa8a2d82ce5f114fb5da1ce53d93e33245b5ee4d96200a0212f2aa3b10decd36"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.244338, -22.705939, -62.476136, -15.36833]
---

# Pozos: Mi riego

El mapa presenta información sobre el proyecto "Pozos: Riego " y su distribución en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_pozos_mi_riego_cqpkrf`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 370
- **Extensión WGS84:** `[-69.244338, -22.705939, -62.476136, -15.36833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_mi_riego_cqpkrf`).
[^metadata]: Metadatos de infospie:layer_pozos_mi_riego_cqpkrf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_mi_riego_cqpkrf/datapackage.json`).
