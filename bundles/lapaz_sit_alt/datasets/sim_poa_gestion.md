---
type: "Dataset"
title: "POA por Gestion"
description: "Programa Operativo Anual por Gestion"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_poa_gestion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_poa_gestion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/metadata.json"
    title: "Metadatos de sim:poa_gestion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_alt_sim_poa_gestion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_poa_gestion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128590
      sha256: "3a11b29dc8257dbdb3c0390e56d45ef636fcad221fc88e65336dfad3f572fbff"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_poa_gestion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1252595
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_poa_gestion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90621
      sha256: "bb912958bf04885b78044404df652e1e2f3bb9417dca2bdcc3ed68872d29e0a7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.249741, -16.600529, -67.62393, -15.664088]
---

# POA por Gestion

Programa Operativo Anual por Gestion

## Ficha técnica

- **Capa original:** `sim:poa_gestion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sim_poa_gestion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_poa_gestion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1438
- **Extensión WGS84:** `[-68.249741, -16.600529, -67.62393, -15.664088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_poa_gestion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_poa_gestion`).
[^metadata]: Metadatos de sim:poa_gestion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_poa_gestion/datapackage.json`).
