---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Zonas de Inundación_ Bolivia"
description: "El mapa muestra la georreferenciación de las diferentes zonas de Inundación ubicadas en el área del Plan Director del Río Grande, establece una tipología de zonas; planicie de inundación ocasional, de ocasional a estacional, de inundación permanente, torrenteras, zonas de riesgo alto, medio y bajo.…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/metadata.json"
    title: "Metadatos de geonode:criogrande_inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Zonas de Inundación_ Bolivia"
    alt_label:
      - "geonode:criogrande_inundacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1150818
      sha256: "de6e952c70650c92774d562dfe511ea0ad1ab7e2f841c3534bbead70399548cd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5874593
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 427142
      sha256: "1f4f81f4c3f5dfe2eb08a6939d1a8955ac2a7272179992733b61d5cbd1638a4c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.605166, -19.955416, -62.626795, -15.927965]
---

# Plan Director de la Cuenca Río Grande - Zonas de Inundación_ Bolivia

El mapa muestra la georreferenciación de las diferentes zonas de Inundación ubicadas en el área del Plan Director del Río Grande, establece una tipología de zonas; planicie de inundación ocasional, de ocasional a estacional, de inundación permanente, torrenteras, zonas de riesgo alto, medio y bajo. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_inundacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-66.605166, -19.955416, -62.626795, -15.927965]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_inundacion`).
[^metadata]: Metadatos de geonode:criogrande_inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_inundacion/datapackage.json`).
