---
type: "Dataset"
title: "Tasa de infestación de chagas (en %) Bolivia_ 2006"
description: "El mapa muestra la tasa de infestación del chagas, en porcentaje por municipios, registrando una infestación mayor al 3%. Misma que se define como la división entre el número de viviendas infestadas de Chagas y el total de viviendas en las que se realizó el rociado sanitario respectivo. Elaborado p…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/metadata.json"
    title: "Metadatos de geonode:tasadeinfestaciondechagasen2006 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de infestación de chagas (en %) Bolivia_ 2006"
    alt_label:
      - "geonode:tasadeinfestaciondechagasen2006"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530480
      sha256: "bdca2bbb4806fd2e23d8b29220909d4feb589df56c3b14aa3a4b874ecbcd691a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24553053
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de infestación de chagas (en %) Bolivia_ 2006

El mapa muestra la tasa de infestación del chagas, en porcentaje por municipios, registrando una infestación mayor al 3%. Misma que se define como la división entre el número de viviendas infestadas de Chagas y el total de viviendas en las que se realizó el rociado sanitario respectivo. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Programa Nacional de Control de Número total de Chagas (Ministerio de Salud y Deportes) y Proyecciones de población (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:tasadeinfestaciondechagasen2006`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2006`).
[^metadata]: Metadatos de geonode:tasadeinfestaciondechagasen2006 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2006/datapackage.json`).
