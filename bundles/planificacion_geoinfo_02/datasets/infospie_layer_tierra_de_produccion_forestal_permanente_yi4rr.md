---
type: "Dataset"
title: "Tierra de Producción Forestal Permanente"
description: "El mapa presenta la distribución de las tierras de producción forestal permanente en la cual son permitidas principalmente el aprovechamiento forestal con Planes de Manejo Forestal aprobados por la Superintendencia Forestal; el otorgamiento de concesiones forestales; la autorización de aprovechamie…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/metadata.json"
    title: "Metadatos de infospie:layer_tierra_de_produccion_forestal_permanente_yi4rr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tierra de Producción Forestal Permanente"
    alt_label:
      - "infospie:layer_tierra_de_produccion_forestal_permanente_yi4rr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3079897
      sha256: "7ca41a7d72803026adac5fc0f048603612c943ffe8908afd24e83595de1bfe1c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084199
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 747988
      sha256: "13bf10409a0b94190e8f1813aea5d1a8dd80c36b0f14ffe208798a103754572a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.500962, -22.707246, -57.453305, -9.671207]
---

# Tierra de Producción Forestal Permanente

El mapa presenta la distribución de las tierras de producción forestal permanente en la cual son permitidas principalmente el aprovechamiento forestal con Planes de Manejo Forestal aprobados por la Superintendencia Forestal; el otorgamiento de concesiones forestales; la autorización de aprovechamiento forestal en áreas Protegidas por el SERNAP en coordinación con la superintendencia forestal; y la utilización forestal en tierras de propiedad privada en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_tierra_de_produccion_forestal_permanente_yi4rr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 379
- **Extensión WGS84:** `[-69.500962, -22.707246, -57.453305, -9.671207]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr`).
[^metadata]: Metadatos de infospie:layer_tierra_de_produccion_forestal_permanente_yi4rr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tierra_de_produccion_forestal_permanente_yi4rr/datapackage.json`).
