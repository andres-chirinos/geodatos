---
type: "Dataset"
title: "Mapa de generación eléctrica en Bolivia, 2015"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/metadata.json"
    title: "Metadatos de geonode:plantas_generacion_wgs84_032015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de generación eléctrica en Bolivia, 2015"
    alt_label:
      - "geonode:plantas_generacion_wgs84_032015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11710
      sha256: "62ebf902cffe98103c144efe9848bad8881650531285c8436e43f658f1a87f15"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39801
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25280
      sha256: "b25d1cb817777cd3074907ff507908705ad668618031fa88309322ac379f3c4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -22.726243, -58.043194, -10.536779]
---

# Mapa de generación eléctrica en Bolivia, 2015

Este mapa representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo.  Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2015 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:plantas_generacion_wgs84_032015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 98
- **Extensión WGS84:** `[-68.762551, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plantas_generacion_wgs84_032015`).
[^metadata]: Metadatos de geonode:plantas_generacion_wgs84_032015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plantas_generacion_wgs84_032015/datapackage.json`).
