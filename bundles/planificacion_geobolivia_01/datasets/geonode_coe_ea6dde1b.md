---
type: "Dataset"
title: "Centro de Operaciones de Emergencia - COE en las ciudades de La Paz y El Alto (2009)"
description: "Información geoespacial de la localización de las instituciones que forman parte del Centro de Operaciones de Emergencia en las ciudades de La Paz y El Alto, constituidas por comisiones para brindar apoyo y rehabilitaciones de áreas afectadas por desastres naturales, antes y después de los desastre…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/metadata.json"
    title: "Metadatos de geonode:coe_ea6dde1b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centro de Operaciones de Emergencia - COE en las ciudades de La Paz y El Alto (2009)"
    alt_label:
      - "geonode:coe_ea6dde1b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14603
      sha256: "c0086be22859c6e44721336d51a098834a879b6f40c7ba523d636c78dc06301d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59339
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26992
      sha256: "361cf28aaa534ca0012c345282937ec779c895ddf8c463f44a8eefa7d3ec197a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199841, -16.543125, -68.057825, -16.472127]
---

# Centro de Operaciones de Emergencia - COE en las ciudades de La Paz y El Alto (2009)

Información geoespacial de la localización de las instituciones que forman parte del Centro de Operaciones de Emergencia en las ciudades de La Paz y El Alto, constituidas por comisiones para brindar apoyo y rehabilitaciones de áreas afectadas por desastres naturales, antes y después de los desastres naturales. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2009.

## Ficha técnica

- **Capa original:** `geonode:coe_ea6dde1b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 120
- **Extensión WGS84:** `[-68.199841, -16.543125, -68.057825, -16.472127]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_coe_ea6dde1b`).
[^metadata]: Metadatos de geonode:coe_ea6dde1b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_coe_ea6dde1b/datapackage.json`).
