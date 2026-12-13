---
type: "Dataset"
title: "Inundaciones en Riberalta, Departamento de Beni, Bolivia Febrero 2014"
description: "Este mapa representa áreas inundadas detectadas por satélite en los alrededores de la ciudad de Riberalta, en el departamento de Beni, Bolivia, usando datos de TerraSAR-X obtenidos el 13 de Febrero de 2014. Las signaturas de agua han sido detectadas principalmente en los alrededores de la ciudad, n…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/metadata.json"
    title: "Metadatos de geonode:flood_water_tsx_20140214_riberalta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inundaciones en Riberalta, Departamento de Beni, Bolivia Febrero 2014"
    alt_label:
      - "geonode:flood_water_tsx_20140214_riberalta"
      - "geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6094471
      sha256: "7d230f19bc780f7df6ff79b53a035f9c48e57f07cfe1aff9db350f73f59b42fc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15585005
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 526702
      sha256: "f20237201ce142c93daee5c6610cba0447435948519ac0f69198faf4769b1ba8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.155721, -11.063077, -66.041495, -10.951506]
---

# Inundaciones en Riberalta, Departamento de Beni, Bolivia Febrero 2014

Este mapa representa áreas inundadas detectadas por satélite en los alrededores de la ciudad de Riberalta, en el departamento de Beni, Bolivia, usando datos de TerraSAR-X obtenidos el 13 de Febrero de 2014. Las signaturas de agua han sido detectadas principalmente en los alrededores de la ciudad, no habiéndose observado masas de agua en el interior de la misma. Es probable que la extensión de las inundaciones haya sido infra estimada a lo largo de las zonas construidas, dadas las especiales características de la imagen de satélite utilizada. Este es un análisis preliminar que aún no ha sido validado en el terreno, elaborado por UNITAR /UNOSAT, instituto de entrenamiento e investigación de la Organización de Naciones Unidas.

## Ficha técnica

- **Capa original:** `geonode:flood_water_tsx_20140214_riberalta`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2607
- **Extensión WGS84:** `[-66.155721, -11.063077, -66.041495, -10.951506]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flood_water_tsx_20140214_riberalta`).
[^metadata]: Metadatos de geonode:flood_water_tsx_20140214_riberalta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flood_water_tsx_20140214_riberalta/datapackage.json`).
