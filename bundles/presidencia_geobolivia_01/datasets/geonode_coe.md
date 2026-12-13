---
type: "Dataset"
title: "Centro de Operaciones de Emergencia - COE en las ciudades de La Paz y El Alto_ 2009"
description: "Este mapa representa la localización de las instituciones que forman parte del Centro de Operaciones de Emergencia en las ciudades de La Paz y El Alto, constituidas por comisiones para brindar apoyo y rehabilitaciones de áreas afectadas por desastres naturales, antes y después de los desastres natu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/metadata.json"
    title: "Metadatos de geonode:coe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centro de Operaciones de Emergencia - COE en las ciudades de La Paz y El Alto_ 2009"
    alt_label:
      - "geonode:coe"
      - "geodatosbolivia_presidencia_geobolivia_geonode_coe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15250
      sha256: "8d3c06b7ca80f2563c6eab70718f153e3b9649445e217e11ba12f3cddd7954c2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57647
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_coe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26992
      sha256: "361cf28aaa534ca0012c345282937ec779c895ddf8c463f44a8eefa7d3ec197a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199841, -16.543125, -68.057825, -16.472127]
---

# Centro de Operaciones de Emergencia - COE en las ciudades de La Paz y El Alto_ 2009

Este mapa representa la localización de las instituciones que forman parte del Centro de Operaciones de Emergencia en las ciudades de La Paz y El Alto, constituidas por comisiones para brindar apoyo y rehabilitaciones de áreas afectadas por desastres naturales, antes y después de los desastres naturales. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2009.

## Ficha técnica

- **Capa original:** `geonode:coe`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_coe`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coe)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 120
- **Extensión WGS84:** `[-68.199841, -16.543125, -68.057825, -16.472127]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_coe) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_coe`).
[^metadata]: Metadatos de geonode:coe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_coe/datapackage.json`).
