---
type: "Dataset"
title: "Cobertura de saneamiento básico (en %) Bolivia (2001)"
description: "Información geoespacial de la cobertura de saneamiento básico del territorio nacional, permitiendo identificar a nivel municipal el porcentaje de población con mejor acceso a servicios sanitarios de deposición de efluentes, higiene y salubridad. Elaborado por la Unidad de Análisis de Políticas Soci…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/metadata.json"
    title: "Metadatos de geonode:coberturadesaneamientobasicoen2001_03be8917 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de saneamiento básico (en %) Bolivia (2001)"
    alt_label:
      - "geonode:coberturadesaneamientobasicoen2001_03be8917"
      - "geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7586786
      sha256: "62cee1683d0e606c83694414840e4c4c8795e74a61ab84335d3d9da1e0691387"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24559625
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2013814
      sha256: "202cb4ac8cf243c4cb54d012ca16651efb71f4b658cbdb97f179ca59597164d5"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Cobertura de saneamiento básico (en %) Bolivia (2001)

Información geoespacial de la cobertura de saneamiento básico del territorio nacional, permitiendo identificar a nivel municipal el porcentaje de población con mejor acceso a servicios sanitarios de deposición de efluentes, higiene y salubridad. Elaborado por la Unidad de Análisis de Políticas Sociales y Económicas en 2006, tomando como referencia datos del año 2001.

## Ficha técnica

- **Capa original:** `geonode:coberturadesaneamientobasicoen2001_03be8917`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coberturadesaneamientobasicoen2001_03be8917`).
[^metadata]: Metadatos de geonode:coberturadesaneamientobasicoen2001_03be8917 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coberturadesaneamientobasicoen2001_03be8917/datapackage.json`).
