---
type: "Dataset"
title: "Mapa de Salares en Bolivia_ 2002"
description: "Este mapa muestra la ubicación geográfica de los salares en Bolivia donde podemos observar al salar de Uyuni, Coipasa, Chiguana y Empexa, que son lagos superficiales en cuyos sedimentos dominan las sales precipitadas por la fuerte evaporación, que a largo plazo siempre es mayor que la alimentación…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_salar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_salar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/metadata.json"
    title: "Metadatos de geonode:salar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Salares en Bolivia_ 2002"
    alt_label:
      - "geonode:salar"
      - "geodatosbolivia_presidencia_geobolivia_geonode_salar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_salar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 55990
      sha256: "b931a0b4d4b27068ca850f501494e565385c84581e445752c4d4376326d47628"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_salar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101049
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_salar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36442
      sha256: "b57a548bc7dc80ffec496e06b7c320b364cbda31ac37dd65835842376549eddd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.634146, -21.236136, -66.927635, -19.020296]
---

# Mapa de Salares en Bolivia_ 2002

Este mapa muestra la ubicación geográfica de los salares en Bolivia donde podemos observar al salar de Uyuni, Coipasa, Chiguana y Empexa, que son lagos superficiales en cuyos sedimentos dominan las sales precipitadas por la fuerte evaporación, que a largo plazo siempre es mayor que la alimentación o entrada de las aguas en la cuenca. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:salar`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_salar`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_salar)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.634146, -21.236136, -66.927635, -19.020296]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_salar) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_salar`).
[^metadata]: Metadatos de geonode:salar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_salar/datapackage.json`).
