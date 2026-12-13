---
type: "Dataset"
title: "Puntos de distribución del Subsidio Prenatal Universal en Bolivia (2015)"
description: "Información geoespacial de la ubicación de 42 puntos de distribución habilitados para la entrega del Subsidio Prenatal Universal por la vida, beneficio social para mujeres embarazas a partir del quinto mes de gestación en 42 centros de entrega. Elaborado por GeoBolivia en base a datos del Ministeri…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/metadata.json"
    title: "Metadatos de geonode:subsidio_f52261ef en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de distribución del Subsidio Prenatal Universal en Bolivia (2015)"
    alt_label:
      - "geonode:subsidio_f52261ef"
      - "geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4036
      sha256: "5de37c8d4d69db3be04ab752d07fa7fb84aea4c0df7aef74da1ceebc15b2bdc8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8248
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20045
      sha256: "516c311aec6c521e9cb25a415700e1d770c48a627b787248de4da4bf4953e715"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.770553, -22.091576, -59.755984, -10.995095]
---

# Puntos de distribución del Subsidio Prenatal Universal en Bolivia (2015)

Información geoespacial de la ubicación de 42 puntos de distribución habilitados para la entrega del Subsidio Prenatal Universal por la vida, beneficio social para mujeres embarazas a partir del quinto mes de gestación en 42 centros de entrega. Elaborado por GeoBolivia en base a datos del Ministerio de Desarrollo Productivo con datos actualizados a octubre de 2015.

## Ficha técnica

- **Capa original:** `geonode:subsidio_f52261ef`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-68.770553, -22.091576, -59.755984, -10.995095]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subsidio_f52261ef`).
[^metadata]: Metadatos de geonode:subsidio_f52261ef en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subsidio_f52261ef/datapackage.json`).
