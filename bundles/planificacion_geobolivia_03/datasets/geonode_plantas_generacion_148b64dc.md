---
type: "Dataset"
title: "Plantas de generación eléctrica Bolivia (2016)"
description: "Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/metadata.json"
    title: "Metadatos de geonode:plantas_generacion_148b64dc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plantas de generación eléctrica Bolivia (2016)"
    alt_label:
      - "geonode:plantas_generacion_148b64dc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10216
      sha256: "4c336dc2ec6c8f73607e82ce0dda7500ecd7af5d3feabd3aff9d9d6b2cb07d16"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36052
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26848
      sha256: "25170f0454dd99ce85a58b03d17f91576bb30fedbb4cb4b825145d4628e0b2d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.762551, -22.726243, -58.043194, -10.536779]
---

# Plantas de generación eléctrica Bolivia (2016)

Distribución y localización espacial de la generación de energía eléctrica en Bolivia mostrando centrales hidroeléctricas que aprovechan la fuerza del agua de los ríos para producir electricidad y termoeléctricas que producen electricidad utilizando energía del petroleo. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2016 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:plantas_generacion_148b64dc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 99
- **Extensión WGS84:** `[-68.762551, -22.726243, -58.043194, -10.536779]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plantas_generacion_148b64dc`).
[^metadata]: Metadatos de geonode:plantas_generacion_148b64dc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plantas_generacion_148b64dc/datapackage.json`).
