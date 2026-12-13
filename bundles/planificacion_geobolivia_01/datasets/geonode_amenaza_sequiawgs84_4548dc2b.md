---
type: "Dataset"
title: "Amenaza por sequia de Achacachi (2012)"
description: "Información geoespacial del grado de amenaza por sequía del Municipio de Achacachi, identificada como un periodo de larga duración sin lluvia que daña el cultivo y reduce significativamente los rendimientos económicos de la región. La sequía comienza cuando se agota el agua disponible del suelo en…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/metadata.json"
    title: "Metadatos de geonode:amenaza_sequiawgs84_4548dc2b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza por sequia de Achacachi (2012)"
    alt_label:
      - "geonode:amenaza_sequiawgs84_4548dc2b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 327659
      sha256: "11e7d89a9fcf66dce76d68377d5f4de535ff3b6bf650960130cfcee093426748"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 684271
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81100
      sha256: "8621f77e8f92f233578daf68bbfa59d7bf481ba6e6f1d781c96d77e585e89433"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904465, -16.220209, -68.493383, -15.853403]
---

# Amenaza por sequia de Achacachi (2012)

Información geoespacial del grado de amenaza por sequía del Municipio de Achacachi, identificada como un periodo de larga duración sin lluvia que daña el cultivo y reduce significativamente los rendimientos económicos de la región. La sequía comienza cuando se agota el agua disponible del suelo en la zona de la raíz, poniendo en riesgo la producción del municipio, para ello se contrastan datos de precipitación pluvial y temperatura media, identificando dos categorías de amenaza: Baja y Muy baja. Elaborado por el programa de Promoción de la Sustentabilidad y Conocimientos Compartidos - PROSUCO con intervención del Programa de Reducción de Riesgos y Desastres PRRD III componente 2, en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequiawgs84_4548dc2b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.904465, -16.220209, -68.493383, -15.853403]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequiawgs84_4548dc2b`).
[^metadata]: Metadatos de geonode:amenaza_sequiawgs84_4548dc2b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequiawgs84_4548dc2b/datapackage.json`).
