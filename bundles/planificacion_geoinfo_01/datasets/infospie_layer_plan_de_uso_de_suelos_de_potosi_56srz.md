---
type: "Dataset"
title: "Plan de uso de suelos de Potosi"
description: "El mapa presenta el plan de uso del suelo del departamento de Potosi el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de utilización del suelo de manera sostenible."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_uso_de_suelos_de_potosi_56srz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de uso de suelos de Potosi"
    alt_label:
      - "infospie:layer_plan_de_uso_de_suelos_de_potosi_56srz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1843643
      sha256: "1a8c1a97160e83063c6f67b6061f28821b6e0c681e1f9cb63eae523acd0ac732"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6297411
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 721878
      sha256: "de8f7c20773bae564689e07df6cc38d8ef5e67fc6c76680d8b1f5f17db518b84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.774265, -22.906813, -64.712828, -17.792016]
---

# Plan de uso de suelos de Potosi

El mapa presenta el plan de uso del suelo del departamento  de Potosi el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de utilización del suelo de manera sostenible.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_uso_de_suelos_de_potosi_56srz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 426
- **Extensión WGS84:** `[-68.774265, -22.906813, -64.712828, -17.792016]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz`).
[^metadata]: Metadatos de infospie:layer_plan_de_uso_de_suelos_de_potosi_56srz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_potosi_56srz/datapackage.json`).
