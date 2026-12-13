---
type: "Dataset"
title: "Comunidades del ANMI Puerto Rico (Polígonos)- GAM Puerto Rico"
description: "Información geográfica (polígonos) de las comunidades que se encuentran al interior del Área Natural de Manejo Integrado \"Bosque Amazónico de Manejo Integral Puerto Rico\", ubicadas en el municipio de Puerto Rico del departamento de Pando."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/metadata.json"
    title: "Metadatos de geonode:mmaya_bami_compol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades del ANMI Puerto Rico (Polígonos)- GAM Puerto Rico"
    alt_label:
      - "geonode:mmaya_bami_compol"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87543
      sha256: "074d659b85ef090229d944277ff4810d1aa8e1b578b95520a25a67576ae65fa7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 245738
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67102
      sha256: "aeb69939a3fc86761986f50f2447e75baaece416c31c73d9c039eb8942daa82f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.588115, -11.391724, -66.995341, -10.990465]
---

# Comunidades del ANMI Puerto Rico (Polígonos)- GAM Puerto Rico

Información geográfica (polígonos) de las comunidades que se encuentran al interior del Área Natural de Manejo Integrado "Bosque Amazónico de Manejo Integral Puerto Rico", ubicadas en el municipio de Puerto Rico del departamento de Pando.

## Ficha técnica

- **Capa original:** `geonode:mmaya_bami_compol`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 104
- **Extensión WGS84:** `[-67.588115, -11.391724, -66.995341, -10.990465]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bami_compol`).
[^metadata]: Metadatos de geonode:mmaya_bami_compol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bami_compol/datapackage.json`).
