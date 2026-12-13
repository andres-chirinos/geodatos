---
type: "Dataset"
title: "Área Natural de Manejo Integrado Bosque de Algarrobos de Tiataco - GAM Arbieto"
description: "Información geográfica del Área Natural de Manejo Integrado Bosque de Algarrobos de Tiataco, creado mediante la Ordenanza Municipal No. 031/2006 del 04 de septiembre de 2006, ubicado en el municipio Arbieto del departamento de Cochabamba. Que tiene como objetivo la protección, conservación y manejo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_algarrobo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Bosque de Algarrobos de Tiataco - GAM Arbieto"
    alt_label:
      - "geonode:mmaya_apm_algarrobo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23285
      sha256: "ad99332b04a61d8402d246399730da0053a9449b1f033545b34ab9615c5f1355"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69517
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24973
      sha256: "4e879ed78b6d0e459080138585a6a112a5def495c7b4c04e6e292c4d0dcd9848"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.016289, -17.604545, -66.002591, -17.586055]
---

# Área Natural de Manejo Integrado Bosque de Algarrobos de Tiataco - GAM Arbieto

Información geográfica del Área Natural de Manejo Integrado Bosque de Algarrobos de Tiataco, creado mediante la Ordenanza Municipal No. 031/2006 del 04 de septiembre de 2006, ubicado en el municipio Arbieto del departamento de Cochabamba. Que tiene como objetivo la protección, conservación y manejo del bosque de "Algarrobos" de la comunidad de Tiataco, que tiene el objetivo de promover su desarrollo turístico, medicinal y cultural.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_algarrobo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.016289, -17.604545, -66.002591, -17.586055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_algarrobo`).
[^metadata]: Metadatos de geonode:mmaya_apm_algarrobo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_algarrobo/datapackage.json`).
