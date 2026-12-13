---
type: "Dataset"
title: "Área Protegida Municipal \"Ibare-Mamoré\" - GAM Santísima Trinidad"
description: "Información geográfica del Área Protegida Municipal \"Ibare-Municipal\", creada a través de la Ordenanza Municipal Nº 06/2011, del 18 de marzo de 2011. Ubicada en el municipio Santísima Trinidad del departamento de Beni; la misma alberga nueve comunidades indígenas y campesina, en su mayoría de orige…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/metadata.json"
    title: "Metadatos de geonode:mmaya_apm_ibare_mamore en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal \"Ibare-Mamoré\" - GAM Santísima Trinidad"
    alt_label:
      - "geonode:mmaya_apm_ibare_mamore"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19162
      sha256: "5f211841fc31fe70738995c9f8bc6d704c5c6ccbad858a354556fa69d44d3997"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33011
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30134
      sha256: "0eb6c4f281a9dc348bb1dbe7fdcbc04953769f7638926933f597b2de6ac3d058"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.060702, -15.049441, -64.90576, -14.748151]
---

# Área Protegida Municipal "Ibare-Mamoré" - GAM Santísima Trinidad

Información geográfica del Área Protegida Municipal "Ibare-Municipal", creada a través de la Ordenanza Municipal Nº 06/2011, del 18 de marzo de 2011. Ubicada en el municipio Santísima Trinidad del departamento de Beni; la misma alberga nueve comunidades indígenas y campesina, en su mayoría de origen trinitario y yuracaré, además de varias estancias ganaderas. Se ubica en los llanos del Beni permitiendo el avance sin obstáculos de sus dos cursos de agua principales, los ríos Ibare y Mamoré que la recorren de norte a sur, junto a los numerosos arroyos que se forman en la llanura.

## Ficha técnica

- **Capa original:** `geonode:mmaya_apm_ibare_mamore`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.060702, -15.049441, -64.90576, -14.748151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_apm_ibare_mamore`).
[^metadata]: Metadatos de geonode:mmaya_apm_ibare_mamore en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_apm_ibare_mamore/datapackage.json`).
