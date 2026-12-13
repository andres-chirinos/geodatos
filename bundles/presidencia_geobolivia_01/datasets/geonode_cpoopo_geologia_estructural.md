---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Geología Estructural_ Bolivia"
description: "El mapa muestra las estructuras geológicas en la Cuenca del Lago Poopó: Fallas, Anticlinales y Sinclinales, dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/metadata.json"
    title: "Metadatos de geonode:cpoopo_geologia_estructural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Geología Estructural_ Bolivia"
    alt_label:
      - "geonode:cpoopo_geologia_estructural"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 93095
      sha256: "a7ca39a286559b543644b073ba5f0413cfcf776d1201620810115aa3026ddb31"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 481434
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80324
      sha256: "a73fe36ee7603feb63aaae3c9f0603470bc27881f12cd6c20654870cf4192385"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.992329, -20.005672, -66.357283, -17.144669]
---

# Plan Director Cuenca Lago Poopó - Geología Estructural_ Bolivia

El mapa muestra las estructuras geológicas en la Cuenca del Lago Poopó: Fallas, Anticlinales y Sinclinales, dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_geologia_estructural`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 590
- **Extensión WGS84:** `[-67.992329, -20.005672, -66.357283, -17.144669]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_geologia_estructural`).
[^metadata]: Metadatos de geonode:cpoopo_geologia_estructural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_geologia_estructural/datapackage.json`).
