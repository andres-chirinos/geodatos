---
type: "Dataset"
title: "Tasa de infestacion de Chagas (en %) Bolivia_ 2003"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/metadata.json"
    title: "Metadatos de geonode:tasadeinfestaciondechagasen2003 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de infestacion de Chagas (en %) Bolivia_ 2003"
    alt_label:
      - "geonode:tasadeinfestaciondechagasen2003"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530480
      sha256: "95f95cb981bc58dfcb298b959161105d2af41f5e17300a8091352695e70e1d6d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24553053
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Tasa de infestacion de Chagas (en %) Bolivia_ 2003

El mapa muestra la tasa de infestación del chagas, en porcentaje por municipios, registrando una infestación mayor al 3%. Misma que se define como la división entre el número de viviendas infestadas de Chagas y el total de viviendas en las que se realizó el rociado sanitario respectivo. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del Programa Nacional de Control de Número total de Chagas (Ministerio de Salud y Deportes) y Proyecciones de población (Instituto Nacional de Estadística) para el año 2003.

## Ficha técnica

- **Capa original:** `geonode:tasadeinfestaciondechagasen2003`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasadeinfestaciondechagasen2003`).
[^metadata]: Metadatos de geonode:tasadeinfestaciondechagasen2003 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasadeinfestaciondechagasen2003/datapackage.json`).
