---
type: "Dataset"
title: "Mapa de tasa de crecimiento intercensal por municipios (1992-2001) de Bolivia_ 2002"
description: "El presente mapa muestra la tasa de crecimiento poblacional donde se utilizaron las tasas de crecimiento intercensal 1992-2001 calculadas por el INE y agrupadas en diferentes clases a partir de herramientas estadísticas que minimiza la suma de las varianzas dentro de cada una de las clases establec…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/metadata.json"
    title: "Metadatos de geonode:tasacrecimiento_muni_02 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de tasa de crecimiento intercensal por municipios (1992-2001) de Bolivia_ 2002"
    alt_label:
      - "geonode:tasacrecimiento_muni_02"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1144461
      sha256: "e10fc6102d638d19841747b7b7774db6472fab410a0efa8d114abdb2f9fc7c90"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3441115
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 383599
      sha256: "cea89ad3e59c3d520d5f73eb98363ab6c1457b27ff33940f0f5bb6818f45fc0e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de tasa de crecimiento intercensal por municipios (1992-2001) de Bolivia_ 2002

El presente mapa muestra la tasa de crecimiento poblacional donde se utilizaron las tasas de crecimiento intercensal 1992-2001 calculadas por el INE y agrupadas en diferentes clases a partir de herramientas estadísticas que minimiza la suma de las varianzas dentro de cada una de las clases establecidas permitiendo de esta manera establecer rangos de valores que no incorporen distorsiones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:tasacrecimiento_muni_02`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 318
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasacrecimiento_muni_02`).
[^metadata]: Metadatos de geonode:tasacrecimiento_muni_02 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasacrecimiento_muni_02/datapackage.json`).
