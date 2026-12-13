---
type: "Dataset"
title: "Red vial completa de las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la red de vías completa de transitabilidad en las ciudades de La Paz y El Alto, siendo un rol preponderante en el crecimiento económico de estas ciudades. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, E…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/metadata.json"
    title: "Metadatos de geonode:red_vial_completa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red vial completa de las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:red_vial_completa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1973549
      sha256: "baf5b0b56eb2e31f85e9297b1bb6d7b3afbd408542c9397b9fb96d7feb8edae4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9903965
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1143670
      sha256: "d0fe05ce081550d732547f6a9e82a3400a47d2fcf763be74a9adc1923666a4cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289961, -16.634111, -68.032932, -16.441533]
---

# Red vial completa de las ciudades de La Paz y El Alto_ 2011

Este mapa representa la red de vías completa de transitabilidad en las ciudades de La Paz y El Alto, siendo un rol preponderante en el crecimiento económico de estas ciudades. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:red_vial_completa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19572
- **Extensión WGS84:** `[-68.289961, -16.634111, -68.032932, -16.441533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_vial_completa`).
[^metadata]: Metadatos de geonode:red_vial_completa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_vial_completa/datapackage.json`).
