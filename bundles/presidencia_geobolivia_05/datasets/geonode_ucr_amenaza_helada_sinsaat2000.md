---
type: "Dataset"
title: "Mapa de amenaza de heladas"
description: "Este mapa muestra la probabilidad de ocurrencia de heladas en el territorio nacional, fenómeno que se presenta cuando la temperatura desciende por debajo del punto de congelamiento. Probabilidad que se expresa en días/año de ocurrencia, en base a datos registrados en estaciones meteorológicas. Publ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/metadata.json"
    title: "Metadatos de geonode:ucr_amenaza_helada_sinsaat2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza de heladas"
    alt_label:
      - "geonode:ucr_amenaza_helada_sinsaat2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 196679
      sha256: "85659170e224b31725a21f3a3d53c445449d3593cda75567000c2a89969dca0d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 362130
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71800
      sha256: "5eb1d035e9ca6132b61dc5c45f1b34d73897cfc094deede47e9c8fa3a9a78ef5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642155, -22.906144, -57.451225, -9.674005]
---

# Mapa de amenaza de heladas

Este mapa muestra la probabilidad de ocurrencia de heladas en el territorio nacional, fenómeno que se presenta cuando la temperatura desciende por debajo del punto de congelamiento. Probabilidad que se expresa en días/año de ocurrencia, en base a datos registrados en estaciones meteorológicas. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria Alerta Temprana - SINSAAT del año 2000 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_amenaza_helada_sinsaat2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.642155, -22.906144, -57.451225, -9.674005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000`).
[^metadata]: Metadatos de geonode:ucr_amenaza_helada_sinsaat2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000/datapackage.json`).
