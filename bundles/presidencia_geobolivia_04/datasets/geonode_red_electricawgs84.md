---
type: "Dataset"
title: "Mapa de la Red Electrica del Municipio de La Paz"
description: "El mapa presenta información de la cobertura de la red de energía eléctrica en el área urbana del Municipio de La Paz de acuerdo a información proporcionada por ELECTROPAZ (actual DELAPAZ), toma en cuenta tanto a las líneas de alta tensión, media y baja tensión que están en operación, tomando como…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/metadata.json"
    title: "Metadatos de geonode:red_electricawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Red Electrica del Municipio de La Paz"
    alt_label:
      - "geonode:red_electricawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2131532
      sha256: "f801b0cd7211e75c255f678fe9890e44091074191df498c5448743699f1935cf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13581694
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1130882
      sha256: "cc2199f1ea8bdfb6fbce70a87b00b7299c6a393447f788bf00043102bf8630ea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167702, -16.569832, -68.033116, -16.44096]
---

# Mapa de la Red Electrica del Municipio de La Paz

El mapa presenta información de la cobertura de la red de energía eléctrica en el área urbana del Municipio de La Paz de acuerdo a información proporcionada por ELECTROPAZ (actual DELAPAZ), toma en cuenta tanto a las líneas de alta tensión, media y baja tensión que están en operación, tomando como referencia el año 2012 en los 7 Macrodistritos del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:red_electricawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31815
- **Extensión WGS84:** `[-68.167702, -16.569832, -68.033116, -16.44096]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_electricawgs84`).
[^metadata]: Metadatos de geonode:red_electricawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_electricawgs84/datapackage.json`).
