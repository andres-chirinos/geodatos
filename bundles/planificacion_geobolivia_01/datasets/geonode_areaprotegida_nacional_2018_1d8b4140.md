---
type: "Dataset"
title: "Áreas protegidas nacionales de Bolivia (2018)"
description: "Información geográfica de 22 áreas protegidas y 11 categorías a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y ras…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/metadata.json"
    title: "Metadatos de geonode:areaprotegida_nacional_2018_1d8b4140 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas protegidas nacionales de Bolivia (2018)"
    alt_label:
      - "geonode:areaprotegida_nacional_2018_1d8b4140"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 794015
      sha256: "f86eba7a27c00bf981cdc8dadb14b5d7395ace858fae2be220dedd1165eff9f7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2252896
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 107723
      sha256: "ba65800eaef0d4aadff594937f1e4055c3aa8ac5263bd91a55722962b3dd9b55"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Áreas protegidas nacionales de Bolivia (2018)

Información geográfica de 22 áreas protegidas y 11 categorías a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma. Elaborado por el SERNAP con datos de categoría, nombre y base legal, actualizados al 31 de mayo de 2018 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:areaprotegida_nacional_2018_1d8b4140`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 67
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areaprotegida_nacional_2018_1d8b4140`).
[^metadata]: Metadatos de geonode:areaprotegida_nacional_2018_1d8b4140 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areaprotegida_nacional_2018_1d8b4140/datapackage.json`).
