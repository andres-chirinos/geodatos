---
type: "Dataset"
title: "Mapa de áreas protegidas nacionales de Bolivia_ 2016"
description: "Este mapa muestra la distribución geográfica del conjunto de áreas protegidas a nivel nacional administradas por el Servicio Nacional de Areas Protegidas (SNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos n…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/metadata.json"
    title: "Metadatos de geonode:areasprotegidas_nacionales2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas nacionales de Bolivia_ 2016"
    alt_label:
      - "geonode:areasprotegidas_nacionales2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 547993
      sha256: "7eac5a70553f7025730c4d8327984be02e1b8be033d4925729adbb4170df55ce"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234747
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106534
      sha256: "22725967edaa494bbdfc686d2950752c986d39594a4455b4d467a37c0a120d1d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Mapa de áreas protegidas nacionales de Bolivia_ 2016

Este mapa muestra la distribución geográfica del conjunto de áreas protegidas a nivel nacional administradas por el Servicio Nacional de Areas Protegidas (SNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) con datos de categoría, nombre y base legal, actualizados al 30 de junio de 2016 a escala 1:1000000. Actualmente se viene trabajando en los limites del área protegida de Amboro y Carrasco.

## Ficha técnica

- **Capa original:** `geonode:areasprotegidas_nacionales2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2016`).
[^metadata]: Metadatos de geonode:areasprotegidas_nacionales2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2016/datapackage.json`).
