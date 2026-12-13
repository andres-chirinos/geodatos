---
type: "Dataset"
title: "Unidades de Conservación del Cóndor en Bolivia"
description: "Unidades de Conservación del Cóndor, Vultur gryphus, muestra la distribución histórica de la especie a nivel nacional para el desarrollo de acciones de conservación de la misma."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/metadata.json"
    title: "Metadatos de geonode:17_uc_condor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades de Conservación del Cóndor en Bolivia"
    alt_label:
      - "geonode:17_uc_condor"
      - "geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 162945
      sha256: "69eb7f13cea7e012ec3eaafdbbac17997c49a87d54d1b7b2935da73b90a64469"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 516177
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40185
      sha256: "09ec497f658c02cb5cc6b84816c63f7050eb85ab95a58eb0f3af48f84ede571e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.262625, -22.906219, -63.093138, -14.484618]
---

# Unidades de Conservación del Cóndor en Bolivia

Unidades de Conservación del Cóndor, Vultur gryphus, muestra la distribución histórica de la especie a nivel nacional para el desarrollo de acciones de conservación de la misma.

## Ficha técnica

- **Capa original:** `geonode:17_uc_condor`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:3395`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.262625, -22.906219, -63.093138, -14.484618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_17_uc_condor`).
[^metadata]: Metadatos de geonode:17_uc_condor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_17_uc_condor/datapackage.json`).
