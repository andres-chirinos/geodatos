---
type: "Dataset"
title: "Mapa preliminar de amenaza de granizo"
description: "Este mapa muestra áreas aproximadas de amenaza de granizo , cuyo tipo de riesgo es independiente ya que se presenta de forma localizada, dependiendo de la intensidad y el tipo de granizo. Por ello se presenta la probabilidad de ocurrencia en días/año, siendo necesario el monitoreo continuo. Publica…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/metadata.json"
    title: "Metadatos de geonode:ucr_amenza_granizada_sinsaat2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa preliminar de amenaza de granizo"
    alt_label:
      - "geonode:ucr_amenza_granizada_sinsaat2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 191570
      sha256: "887f3f2f29a12f6f829e97f94e16309cfdf35deca0c2ee746fc7a29bddc2a5f9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 354262
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68944
      sha256: "3dd057bb7c65f33cb8a009aa97dd9f4b7b033df1706c2f6d614569fd6c012f13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643395, -22.904244, -57.452465, -9.672104]
---

# Mapa preliminar de amenaza de granizo

Este mapa muestra áreas aproximadas de amenaza de granizo , cuyo tipo de riesgo es independiente ya que se presenta de forma localizada, dependiendo de la intensidad y el tipo de granizo. Por ello se presenta la probabilidad de ocurrencia en días/año, siendo necesario el monitoreo continuo. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria  Alerta Temprana - SINSAAT del año 2001 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_amenza_granizada_sinsaat2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.643395, -22.904244, -57.452465, -9.672104]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_amenza_granizada_sinsaat2000`).
[^metadata]: Metadatos de geonode:ucr_amenza_granizada_sinsaat2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_amenza_granizada_sinsaat2000/datapackage.json`).
