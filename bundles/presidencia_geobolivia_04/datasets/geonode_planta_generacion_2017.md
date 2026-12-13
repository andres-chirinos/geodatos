---
type: "Dataset"
title: "Plantas de generación eléctrica Bolivia_ 2017"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/metadata.json"
    title: "Metadatos de geonode:planta_generacion_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica Bolivia_ 2017"
    alt_label:
      - "geonode:planta_generacion_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11403
      sha256: "229afa9374fcf4c22555e6a4c4961b25ac93455a84f7a04569c121aece7d557b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42881
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24224
      sha256: "bc6c732b6eb16e6ae39b971105dc089111d5a0fa7ce4b1c4e9ecb6ecf4095894"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.815806, -22.726243, -58.043194, -10.536779]
---

# Plantas de generación eléctrica Bolivia_ 2017

Este mapa representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2017 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:planta_generacion_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 103
- **Extensión WGS84:** `[-68.815806, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2017`).
[^metadata]: Metadatos de geonode:planta_generacion_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2017/datapackage.json`).
