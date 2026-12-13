---
type: "Dataset"
title: "Mapa Proyectos Sudamérica (Puntos) COSIPLAN_ 2015"
description: "Puntos que representan la ubicación geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones. La conformación de esta Cartera fue posible a partir del desarrollo y la aplicación de la Metodología de Planificación Territorial Indicativ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/metadata.json"
    title: "Metadatos de geonode:proyectos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Proyectos Sudamérica (Puntos) COSIPLAN_ 2015"
    alt_label:
      - "geonode:proyectos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39528
      sha256: "41e612a984d1ae7daa364c9b1ab34465fd9be19e691a33470a270ff28540c4f3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 234277
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43985
      sha256: "c866a0cf8b6c1e451f84a3e58d02a4d67bbcb7e970994f42d8599ecb8c57d775"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.11306, -45.862778, -35.473868, 11.370027]
---

# Mapa Proyectos Sudamérica (Puntos) COSIPLAN_ 2015

Puntos que representan la ubicación geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones. La conformación de esta Cartera fue posible a partir del desarrollo y la aplicación de la Metodología de Planificación Territorial Indicativa. Esta Metodología parte de la identificación de Ejes de Integración y Desarrollo (EIDs), los cuales organizan el territorio suramericano y ordenan la Cartera de Proyectos. La aplicación de esta metodología se llevó a cabo a través de las reuniones de los Grupos Técnicos Ejecutivos (GTEs) bajo un esquema de trabajo participativo de los doce países.

## Ficha técnica

- **Capa original:** `geonode:proyectos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-81.11306, -45.862778, -35.473868, 11.370027]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos`).
[^metadata]: Metadatos de geonode:proyectos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos/datapackage.json`).
