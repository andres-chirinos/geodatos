---
type: "Dataset"
title: "Reporte Radio bases NUEVATEL_ 2024"
description: "Información geográfica de estaciones base de la empresa telefónica NUEVATEL en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, además de monit…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/metadata.json"
    title: "Metadatos de geonode:reporte_radiobases_nuevatel_nov en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reporte Radio bases NUEVATEL_ 2024"
    alt_label:
      - "geonode:reporte_radiobases_nuevatel_nov"
      - "geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 175064
      sha256: "943a1d99c4e6f5edb9927eaba2f5c40ad2d780bb2f040d506928ff529bce36f2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2064933
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68798
      sha256: "0222934e8877e2c6b2ad2c412b150fe6657d688009691c556cba711f8fbd9fcd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.558806, -22.74006, -57.71279, -10.057444]
---

# Reporte Radio bases NUEVATEL_ 2024

Información geográfica de estaciones base de la empresa telefónica NUEVATEL en el territorio nacional, una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda y la estación de control y conmutación, además de monitorear la comunicación de los usuarios. Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte en el año 2024.

## Ficha técnica

- **Capa original:** `geonode:reporte_radiobases_nuevatel_nov`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3965
- **Extensión WGS84:** `[-69.558806, -22.74006, -57.71279, -10.057444]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_reporte_radiobases_nuevatel_nov`).
[^metadata]: Metadatos de geonode:reporte_radiobases_nuevatel_nov en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_reporte_radiobases_nuevatel_nov/datapackage.json`).
