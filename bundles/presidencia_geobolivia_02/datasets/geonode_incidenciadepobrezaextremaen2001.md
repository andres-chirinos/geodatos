---
type: "Dataset"
title: "Mapa de incidencia de pobreza extrema (en %) Bolivia_ 2001"
description: "Este mapa muestra los niveles de pobreza extrema en el país a nivel municipal. Calculado el estado más severo de pobreza en base al porcentaje de personas que no pueden satisfacer varias de las necesidades básicas para vivir como alimento, agua potable, techo, sanidad, y cuidado de la salud. Elabor…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/metadata.json"
    title: "Metadatos de geonode:incidenciadepobrezaextremaen2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de incidencia de pobreza extrema (en %) Bolivia_ 2001"
    alt_label:
      - "geonode:incidenciadepobrezaextremaen2001"
      - "geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530498
      sha256: "5090ffbf99aa2ca9c1384b0baef0c8ab5a0882f1701f4753d38e9b255dde7fed"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24553721
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Mapa de incidencia de pobreza extrema (en %) Bolivia_ 2001

Este mapa muestra los niveles de pobreza extrema en el país a nivel municipal. Calculado el estado más severo de pobreza en base al porcentaje de personas que no pueden satisfacer varias de las necesidades básicas para vivir como alimento, agua potable, techo, sanidad, y cuidado de la salud. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos de la Encuesta de hogares (Instituto Nacional de Estadística) del año 2001.

## Ficha técnica

- **Capa original:** `geonode:incidenciadepobrezaextremaen2001`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_incidenciadepobrezaextremaen2001`).
[^metadata]: Metadatos de geonode:incidenciadepobrezaextremaen2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_incidenciadepobrezaextremaen2001/datapackage.json`).
