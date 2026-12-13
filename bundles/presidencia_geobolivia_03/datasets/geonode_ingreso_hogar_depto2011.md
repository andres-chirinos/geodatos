---
type: "Dataset"
title: "Ingreso Per Cápita por Hogar 2011_ Bolivia"
description: "Este mapa muestra el ingreso promedio por cada individuo dentro de un hogar, expresado en monto de bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto N…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/metadata.json"
    title: "Metadatos de geonode:ingreso_hogar_depto2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ingreso Per Cápita por Hogar 2011_ Bolivia"
    alt_label:
      - "geonode:ingreso_hogar_depto2011"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012239
      sha256: "91b6c122f22c125a0742b3dbffba60354b383e0fe7b81843f8702781e944efa6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248488
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179156
      sha256: "2ac2799de4713e629e258b6d44b40a5a5226b9c15f7f755e1ae387576933c6a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Ingreso Per Cápita por Hogar 2011_ Bolivia

Este mapa muestra el ingreso promedio por cada individuo dentro de un hogar, expresado en monto de bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto Nacional de Estadística, quien usó la Encuesta de Hogares del año 2011, a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:ingreso_hogar_depto2011`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2011`).
[^metadata]: Metadatos de geonode:ingreso_hogar_depto2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2011/datapackage.json`).
