---
type: "Dataset"
title: "Plan de uso de suelos de Chuquisaca"
description: "El mapa presenta el plan de uso del suelo del departamento de Chuquisaca, el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de utilización del suelo de manera sostenible."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/metadata.json"
    title: "Metadatos de infospie:layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de uso de suelos de Chuquisaca"
    alt_label:
      - "infospie:layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1196652
      sha256: "caaf86d8f0b427eb6b687d23cbf6f9bfdf0c698057c3480400524a03bfc3eb6b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4133256
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 379328
      sha256: "8bf747cf744bdb07970717b7973db90c5bcdd3e8fb85b29f2eb649ffdcfa4177"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.69334, -21.512463, -62.195997, -18.344632]
---

# Plan de uso de suelos de Chuquisaca

El mapa presenta el plan de uso del suelo del departamento de Chuquisaca, el cual es un instrumento técnico normativo del ordenamiento territorial que determina las opciones de utilización del suelo de manera sostenible.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 424
- **Extensión WGS84:** `[-65.69334, -21.512463, -62.195997, -18.344632]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n`).
[^metadata]: Metadatos de infospie:layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_de_uso_de_suelos_de_chuquisaca_34v8n/datapackage.json`).
