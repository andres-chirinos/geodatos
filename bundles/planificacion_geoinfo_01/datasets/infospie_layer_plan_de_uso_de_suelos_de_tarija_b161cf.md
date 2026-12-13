---
type: "Dataset"
title: "Plan de uso de suelos de Tarija"
description: "El mapa presenta el plan de Uso del Suelo de Tarija el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de utilización del suelo de manera sostenible"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_uso_de_suelos_de_tarija_b161cf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de uso de suelos de Tarija"
    alt_label:
      - "infospie:layer_plan_de_uso_de_suelos_de_tarija_b161cf"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 591607
      sha256: "148af3daa448519af699f0a02c7a5be6c5da28894714a5615f828e7cf05da346"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2065329
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 333693
      sha256: "276e9c45d2b8d3f8069f05e67ff74f8205e9d144ce171c5adbc3425d5cbd1e8a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.418067, -22.914055, -62.260631, -20.886504]
---

# Plan de uso de suelos de Tarija

El mapa presenta el  plan de Uso del Suelo  de Tarija el cual  es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de utilización del suelo de manera sostenible

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_uso_de_suelos_de_tarija_b161cf`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 388
- **Extensión WGS84:** `[-65.418067, -22.914055, -62.260631, -20.886504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf`).
[^metadata]: Metadatos de infospie:layer_plan_de_uso_de_suelos_de_tarija_b161cf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_tarija_b161cf/datapackage.json`).
