---
type: "Dataset"
title: "Mapa de cobertura de saneamiento básico (en %) Bolivia_ 2001"
description: "El mapa muestra la cobertura de saneamiento básico del territorio nacional, permitiendo identificar a nivel municipal el porcentaje de población con mejor acceso a servicios sanitarios de deposición de efluentes, higiene y salubridad. Elaborado por la Unidad de Análisis de Políticas Sociales y Econ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/metadata.json"
    title: "Metadatos de geonode:coberturadesaneamientobasicoen2001 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de cobertura de saneamiento básico (en %) Bolivia_ 2001"
    alt_label:
      - "geonode:coberturadesaneamientobasicoen2001"
      - "geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9530528
      sha256: "9c74462d4a42d61543ecacdb350d7c4f6a1dc8a01709d2dd17f744114c77bc9d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24555057
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Mapa de cobertura de saneamiento básico (en %) Bolivia_ 2001

El mapa muestra la cobertura de saneamiento básico del territorio nacional, permitiendo identificar a nivel municipal el porcentaje de población con mejor acceso a servicios sanitarios de deposición de efluentes, higiene y salubridad. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del año 2001.

## Ficha técnica

- **Capa original:** `geonode:coberturadesaneamientobasicoen2001`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coberturadesaneamientobasicoen2001`).
[^metadata]: Metadatos de geonode:coberturadesaneamientobasicoen2001 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coberturadesaneamientobasicoen2001/datapackage.json`).
