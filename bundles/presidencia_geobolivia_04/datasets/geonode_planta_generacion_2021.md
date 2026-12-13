---
type: "Dataset"
title: "Plantas de generación eléctrica Bolivia_ 2021"
description: "Este mapa representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/metadata.json"
    title: "Metadatos de geonode:planta_generacion_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica Bolivia_ 2021"
    alt_label:
      - "geonode:planta_generacion_2021"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11745
      sha256: "1734dbacede87b1210fff3961568080ba3524ac8920e9182fe9eee3242e03934"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42934
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24745
      sha256: "42521c7449b1571e570c4ca7d02192dc003f5fe45f214af0d5227103e8e98cf7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.770856, -22.726243, -57.748415, -10.536779]
---

# Plantas de generación eléctrica Bolivia_ 2021

Este mapa representa la distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petróleo, a escala 1:4.500.000. Elaborado por la Autoridad de Fiscalización y Tecnología Nuclear (AETN) con datos de la gestión 2021.

## Ficha técnica

- **Capa original:** `geonode:planta_generacion_2021`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-68.770856, -22.726243, -57.748415, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planta_generacion_2021`).
[^metadata]: Metadatos de geonode:planta_generacion_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planta_generacion_2021/datapackage.json`).
