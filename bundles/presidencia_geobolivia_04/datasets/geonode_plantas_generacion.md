---
type: "Dataset"
title: "Plantas de generación eléctrica Bolivia_ 2016"
description: "Este mapa representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Ela…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/metadata.json"
    title: "Metadatos de geonode:plantas_generacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica Bolivia_ 2016"
    alt_label:
      - "geonode:plantas_generacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10078
      sha256: "94ed993734a7c873072f312b5a5f6294e7d45e86c1a9a6457fdc412b6ef89840"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34675
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26848
      sha256: "25170f0454dd99ce85a58b03d17f91576bb30fedbb4cb4b825145d4628e0b2d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -22.726243, -58.043194, -10.536779]
---

# Plantas de generación eléctrica Bolivia_ 2016

Este mapa representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2016 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:plantas_generacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 99
- **Extensión WGS84:** `[-68.762551, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion`).
[^metadata]: Metadatos de geonode:plantas_generacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion/datapackage.json`).
