---
type: "Dataset"
title: "Cobertura de agua potable (en %) Bolivia_ 1992"
description: "El mapa muestra el indicador de cobertura de agua potable por municipio. A partir de los cuales se identifica una brecha existente para el servicio de agua potable en el área urbana de 60 puntos porcentuales más alta que en las áreas rurales. Identificando municipios cuyo % de cobertura de agua pot…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/metadata.json"
    title: "Metadatos de geonode:coberturadeaguapotableen1992 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de agua potable (en %) Bolivia_ 1992"
    alt_label:
      - "geonode:coberturadeaguapotableen1992"
      - "geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530452
      sha256: "7711d680eae5eadeeea5f069ecce811732cce58d06856de5ad0526848fcaa71d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24551049
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Cobertura de agua potable (en %) Bolivia_ 1992

El mapa muestra el indicador de cobertura de agua potable por municipio. A partir de los cuales se identifica una brecha existente para el servicio de agua potable en el área urbana de 60 puntos porcentuales más alta que en las áreas rurales. Identificando municipios cuyo % de cobertura de agua potable es mínimo, para definir el nivel de inversión para el desarrollo y acortar las brechas existentes entre la cobertura de agua potable y saneamiento. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del año 1992.

## Ficha técnica

- **Capa original:** `geonode:coberturadeaguapotableen1992`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturadeaguapotableen1992`).
[^metadata]: Metadatos de geonode:coberturadeaguapotableen1992 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadeaguapotableen1992/datapackage.json`).
