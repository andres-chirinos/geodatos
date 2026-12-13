---
type: "Dataset"
title: "Áreas Prioritarias para Manejo de Castaña y Asaí"
description: "La cobertura representa las áreas de manejo y aprovechamiento de los frutos no maderables (castaña y asaí) que proporcionan los bosques de Pando y el Norte de La Paz."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/metadata.json"
    title: "Metadatos de geonode:mmayacastanayasai en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Prioritarias para Manejo de Castaña y Asaí"
    alt_label:
      - "geonode:mmayacastanayasai"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 299964
      sha256: "4ce7e7769b6098117b49b2617899af645af8f3db1b2ad8dba4deebe152fcfd44"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 566232
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49643
      sha256: "8dda68834a91956d366e481a93519007fcf7e3a67ffb62f73b7e2ca4d41d2015"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574407, -15.958419, -62.543334, -9.669631]
---

# Áreas Prioritarias para Manejo de Castaña y Asaí

La cobertura representa las áreas de manejo y aprovechamiento de los frutos no maderables (castaña y asaí) que proporcionan los bosques de Pando y el Norte de La Paz.

## Ficha técnica

- **Capa original:** `geonode:mmayacastanayasai`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.574407, -15.958419, -62.543334, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmayacastanayasai`).
[^metadata]: Metadatos de geonode:mmayacastanayasai en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmayacastanayasai/datapackage.json`).
