---
type: "Dataset"
title: "Deforestación 2017"
description: "El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2017, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/metadata.json"
    title: "Metadatos de infospie:layer_deforestacion_2017_gjenw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación 2017"
    alt_label:
      - "infospie:layer_deforestacion_2017_gjenw"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8276990
      sha256: "a6ccb5c59e423f1459c079385e3da2087652cc525920f74a9a783bd7057cc592"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99761173
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5624212
      sha256: "ed9a81420608cb0e40da74452cfd5d7c613e6916fe941a4d8c316b7524b72e27"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.548468, -22.867963, -57.564043, -9.694529]
---

# Deforestación 2017

El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2017, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_deforestacion_2017_gjenw`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 137129
- **Extensión WGS84:** `[-69.548468, -22.867963, -57.564043, -9.694529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2017_gjenw`).
[^metadata]: Metadatos de infospie:layer_deforestacion_2017_gjenw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2017_gjenw/datapackage.json`).
