---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Presas PERTT_ Bolivia"
description: "Cobertura de presas, elaborada en base a datos alfanuméricos y coordenadas del Programa de Rehabilitación de Tierras de Tarij PERTT. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_presa_pertt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Presas PERTT_ Bolivia"
    alt_label:
      - "geonode:cguadalquivir_presa_pertt"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6582
      sha256: "d44364773d747171593b7acce0b8af4b604f33fec987738410a3df403b35ca63"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12574
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25202
      sha256: "ce1b70fc9ada8f173617bb8ac18ec6f39658b53a1891b770dabce87578f74a77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.887967, -21.864429, -64.510196, -21.333548]
---

# Plan Director de la Cuenca Río Guadalquivir - Presas PERTT_ Bolivia

Cobertura de presas, elaborada en base a datos alfanuméricos y coordenadas del Programa de Rehabilitación de Tierras de Tarij PERTT. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_presa_pertt`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-64.887967, -21.864429, -64.510196, -21.333548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cguadalquivir_presa_pertt`).
[^metadata]: Metadatos de geonode:cguadalquivir_presa_pertt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cguadalquivir_presa_pertt/datapackage.json`).
