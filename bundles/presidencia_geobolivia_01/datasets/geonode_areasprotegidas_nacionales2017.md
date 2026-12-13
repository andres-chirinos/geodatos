---
type: "Dataset"
title: "Mapa de áreas protegidas nacionales de Bolivia_ 2017"
description: "Este mapa muestra la distribución geográfica del conjunto de áreas protegidas a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/metadata.json"
    title: "Metadatos de geonode:areasprotegidas_nacionales2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas nacionales de Bolivia_ 2017"
    alt_label:
      - "geonode:areasprotegidas_nacionales2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 547505
      sha256: "0e493fbe9176e382b661423bfc7076bfad7e8d418e3dc4be052871e8c600f896"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1233835
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106461
      sha256: "4f308cac35544b4fc703840ada10909e99a16f15c23f9dcd077e75b21fe71587"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Mapa de áreas protegidas nacionales de Bolivia_ 2017

Este mapa muestra la distribución geográfica del conjunto de áreas protegidas a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma. Elaborado por el SERNAP con datos de categoría, nombre y base legal, actualizados al 31 de marzo de 2017 a escala 1:1000000. Actualmente no se tiene límites definidos entre las áreas protegidas de Amboro y Carrasco en su intersección, el área protegida de Toro Toro presenta modificaciones en sus límites.

## Ficha técnica

- **Capa original:** `geonode:areasprotegidas_nacionales2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areasprotegidas_nacionales2017`).
[^metadata]: Metadatos de geonode:areasprotegidas_nacionales2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areasprotegidas_nacionales2017/datapackage.json`).
