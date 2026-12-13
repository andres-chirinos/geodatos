---
type: "Dataset"
title: "POA por Gestion"
description: "Programa Operativo Anual por Gestion"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sim_poa_gestion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sim_poa_gestion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/metadata.json"
    title: "Metadatos de sim:poa_gestion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "POA por Gestion"
    alt_label:
      - "sim:poa_gestion"
      - "geodatosbolivia_lapaz_sit_sim_poa_gestion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sim_poa_gestion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 127902
      sha256: "38b6acd00f74e043a42495de19bc50521967ba52d3129b9530d3143182aaaa3a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sim_poa_gestion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1188737
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sim_poa_gestion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86259
      sha256: "3de572bf4c66cacba4b388754de93510de3a32c05e65c65b40f1215883c890af"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.249741, -16.600529, -67.62393, -15.664088]
---

# POA por Gestion

Programa Operativo Anual por Gestion

## Ficha técnica

- **Capa original:** `sim:poa_gestion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sim_poa_gestion`](https://archive.org/details/geodatosbolivia_lapaz_sit_sim_poa_gestion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1438
- **Extensión WGS84:** `[-68.249741, -16.600529, -67.62393, -15.664088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sim_poa_gestion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sim_poa_gestion`).
[^metadata]: Metadatos de sim:poa_gestion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sim_poa_gestion/datapackage.json`).
