---
type: "Dataset"
title: "Bosques Intactos - Gestión 2020"
description: "Cobertura de distribución espacial de bosques que no han sido fragmentados y mantienen su integridad natural y por lo tanto sus funciones. Obtenido de Global Forest Watch 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/metadata.json"
    title: "Metadatos de geonode:1_bosques_intactos_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bosques Intactos - Gestión 2020"
    alt_label:
      - "geonode:1_bosques_intactos_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4938410
      sha256: "4ec87feb33c84207b2531f273c8a0f308632cd59f042e20d870d847833214e47"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12703691
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 502675
      sha256: "bdbd2acf9ba791cb30f7c0575bbe91c173b395e5764e723c4e3207259e571083"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.083687, -22.59031, -57.568949, -9.69759]
---

# Bosques Intactos - Gestión 2020

Cobertura de distribución espacial de bosques que no han sido fragmentados y mantienen su integridad natural y por lo tanto sus funciones. Obtenido de Global Forest Watch 2020.

## Ficha técnica

- **Capa original:** `geonode:1_bosques_intactos_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.083687, -22.59031, -57.568949, -9.69759]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_1_bosques_intactos_2020`).
[^metadata]: Metadatos de geonode:1_bosques_intactos_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_1_bosques_intactos_2020/datapackage.json`).
