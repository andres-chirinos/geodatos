---
type: "Dataset"
title: "Viveros del Municipio El Alto (2015)"
description: "La información geográfica muestra la ubicación y características del Vivero Municipal del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de E…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/metadata.json"
    title: "Metadatos de geonode:elalto_viveros_municipales_d3151b36 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viveros del Municipio El Alto (2015)"
    alt_label:
      - "geonode:elalto_viveros_municipales_d3151b36"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5805
      sha256: "d8b47619bf5084c132e0763f153156c69fbe94167e0da2d5dd2197c51a88cd52"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6565
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21787
      sha256: "2064aa2fdb8dfe28c99fcaa461485cc0dbe3a9efe7d23b14a2f08664dba4d875"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.251466, -16.553987, -68.151011, -16.49729]
---

# Viveros del Municipio El Alto (2015)

La información geográfica muestra la ubicación y características del Vivero Municipal del Municipio de El Alto, con sistema de referencia WGS 84, proyección UTM Zona 19 Sur a escala 1:1000. Obtenida a través de relevamiento de campo. Información proporcionada del Atlas Geográfico del Municipio de El Alto gestión 2015.

## Ficha técnica

- **Capa original:** `geonode:elalto_viveros_municipales_d3151b36`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.251466, -16.553987, -68.151011, -16.49729]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_viveros_municipales_d3151b36`).
[^metadata]: Metadatos de geonode:elalto_viveros_municipales_d3151b36 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_viveros_municipales_d3151b36/datapackage.json`).
