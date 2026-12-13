---
type: "Dataset"
title: "Isotermas"
description: "El mapa muestra los valores de temperatura a nivel nacional, representados en forma de líneas \"isotermas”."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/metadata.json"
    title: "Metadatos de infospie:layer_isotermas_xi75xj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isotermas"
    alt_label:
      - "infospie:layer_isotermas_xi75xj"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 91371
      sha256: "df9d7c8b23f32d55340392dace183984734feaad4c170861056d0d7539ca8a68"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 246415
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75764
      sha256: "c5d2b12024d8b1bf07e3cef815a44eed83ce6a4306ea0d003485c0498cd047ef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.59259, -22.885086, -57.869597, -10.325463]
---

# Isotermas

El mapa muestra los valores de temperatura a nivel nacional, representados en forma de líneas "isotermas”.

## Ficha técnica

- **Capa original:** `infospie:layer_isotermas_xi75xj`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-69.59259, -22.885086, -57.869597, -10.325463]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isotermas_xi75xj`).
[^metadata]: Metadatos de infospie:layer_isotermas_xi75xj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isotermas_xi75xj/datapackage.json`).
