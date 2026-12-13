---
type: "Dataset"
title: "Primer orden2013"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/metadata.json"
    title: "Metadatos de geonode:primer_orden2013_a76d13a8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Primer orden2013"
    alt_label:
      - "geonode:primer_orden2013_a76d13a8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34364
      sha256: "5117dc3d6e51048ab97b302492bd8142760d73af7a00d3e9b98a1d130e5d97e1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 121068
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42579
      sha256: "3bf06ed213e939d9532e4152f3f2a424f3cab3f39dd99df44d7df845f5e82ef7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.446262, -22.762409, -57.799155, -10.82152]
---

# Primer orden2013

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:primer_orden2013_a76d13a8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 447
- **Extensión WGS84:** `[-69.446262, -22.762409, -57.799155, -10.82152]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_primer_orden2013_a76d13a8`).
[^metadata]: Metadatos de geonode:primer_orden2013_a76d13a8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_primer_orden2013_a76d13a8/datapackage.json`).
