---
type: "Dataset"
title: "Áreas protegidas nacionales de Bolivia (2017)"
description: "Información geoespacial de la distribución geográfica del conjunto de áreas protegidas a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/metadata.json"
    title: "Metadatos de geonode:areasprotegidas_nacionales2017_79535c3a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas protegidas nacionales de Bolivia (2017)"
    alt_label:
      - "geonode:areasprotegidas_nacionales2017_79535c3a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 507723
      sha256: "7b6cc43bfbfa431eb792abab4e1343348988541fe3003e78ab0217acc04092ce"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234656
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106485
      sha256: "7028252d5b0a092c5c2ab520be69bc189a8e698580e10a4086184d6c3464830d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Áreas protegidas nacionales de Bolivia (2017)

Información geoespacial de la distribución geográfica del conjunto de áreas protegidas a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma. Elaborado por el SERNAP con datos de categoría, nombre y base legal, actualizados al 31 de marzo de 2017 a escala 1:1000000. Actualmente no se tiene límites definidos entre las áreas protegidas de Amboro y Carrasco en su intersección, el área protegida de Toro Toro presenta modificaciones en sus límites.

## Ficha técnica

- **Capa original:** `geonode:areasprotegidas_nacionales2017_79535c3a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasprotegidas_nacionales2017_79535c3a`).
[^metadata]: Metadatos de geonode:areasprotegidas_nacionales2017_79535c3a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasprotegidas_nacionales2017_79535c3a/datapackage.json`).
