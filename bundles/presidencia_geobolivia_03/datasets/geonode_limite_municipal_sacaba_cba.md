---
type: "Dataset"
title: "Límite del Gobierno Autónomo Municipal de Sacaba Departamento de Cochabamba, Bolivia"
description: "El mapa muestra el límite referencial del Gobierno Autónomo Municipal de Sacaba del departamento de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/metadata.json"
    title: "Metadatos de geonode:limite_municipal_sacaba_cba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite del Gobierno Autónomo Municipal de Sacaba Departamento de Cochabamba, Bolivia"
    alt_label:
      - "geonode:limite_municipal_sacaba_cba"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20525
      sha256: "ecbc008708a76b24a4d581f24edb41f5c43a46b34068911b98078a48235951f2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34920
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26988
      sha256: "9f36764054e396777fc0172fdc76f37ea103deeac09537db0d09d322889b56fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.257295, -17.510496, -65.690858, -16.762685]
---

# Límite del Gobierno Autónomo Municipal de Sacaba Departamento de Cochabamba, Bolivia

El mapa muestra el límite referencial del Gobierno Autónomo Municipal de Sacaba del departamento de Cochabamba.

## Ficha técnica

- **Capa original:** `geonode:limite_municipal_sacaba_cba`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.257295, -17.510496, -65.690858, -16.762685]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_municipal_sacaba_cba`).
[^metadata]: Metadatos de geonode:limite_municipal_sacaba_cba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_municipal_sacaba_cba/datapackage.json`).
