---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Ecorregiones (2016)"
description: "Información geoespacial de la zonificación de las ecorregiones en el marco en la Cuenca del Río Mizque, los tipos son: Tierras altas, valles secos y bosques húmedo y subhúmedo. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha septiembr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/metadata.json"
    title: "Metadatos de geonode:criomizque_ecoregiones_a1980d2b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Ecorregiones (2016)"
    alt_label:
      - "geonode:criomizque_ecoregiones_a1980d2b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 352985
      sha256: "b3653350953b2c16a1f71824f2f012bbbe9341a534200903d3ed6c858da54cfa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 691684
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60311
      sha256: "1f9d196669eb24b3d278d337797f07d9fb7411a0ba51344d02a872b46a5efeaa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791863, -18.734165, -64.111134, -17.490287]
---

# Plan Director Cuenca Río Mizque - Ecorregiones (2016)

Información geoespacial de la zonificación de las ecorregiones en el marco en la Cuenca del Río Mizque, los tipos son: Tierras altas, valles secos y bosques húmedo y subhúmedo. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_ecoregiones_a1980d2b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.791863, -18.734165, -64.111134, -17.490287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_ecoregiones_a1980d2b`).
[^metadata]: Metadatos de geonode:criomizque_ecoregiones_a1980d2b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_ecoregiones_a1980d2b/datapackage.json`).
