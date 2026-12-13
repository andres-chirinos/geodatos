---
type: "Dataset"
title: "Mapa de capitales departamentales en Bolivia_ 2002"
description: "El presente mapa representa la distribución geográfica de las principales capitales departamentales en Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/metadata.json"
    title: "Metadatos de geonode:capitaldepartamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de capitales departamentales en Bolivia_ 2002"
    alt_label:
      - "geonode:capitaldepartamental"
      - "geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2369
      sha256: "e656e44984d62e42b417fd815fab63e88e99ab7306b3e9eb035bfde029167f80"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2301
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18289
      sha256: "96363b30482ff7b16622e8a18ff89d24c50302518aba10e545697fa8e846ea1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.776889, -21.530008, -63.179564, -11.033967]
---

# Mapa de capitales departamentales en Bolivia_ 2002

El presente mapa representa la distribución geográfica de las principales capitales departamentales en Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:capitaldepartamental`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.776889, -21.530008, -63.179564, -11.033967]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_capitaldepartamental`).
[^metadata]: Metadatos de geonode:capitaldepartamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_capitaldepartamental/datapackage.json`).
