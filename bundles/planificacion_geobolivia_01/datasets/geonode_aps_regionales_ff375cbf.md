---
type: "Dataset"
title: "Áreas protegidas regionales"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/metadata.json"
    title: "Metadatos de geonode:aps_regionales_ff375cbf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas protegidas regionales"
    alt_label:
      - "geonode:aps_regionales_ff375cbf"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28964
      sha256: "44c9e938889c76a51ee56ac6cb7566282529fb8fad6ab5ca73bbf67c94f5bcd2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58043
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28912
      sha256: "b4f3a52c6af097e44b512736841302ff3905d6d12e0007104c354314c2297d18"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.085662, -21.503062, -62.454517, -13.583175]
---

# Áreas protegidas regionales

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:aps_regionales_ff375cbf`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.085662, -21.503062, -62.454517, -13.583175]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_regionales_ff375cbf`).
[^metadata]: Metadatos de geonode:aps_regionales_ff375cbf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_regionales_ff375cbf/datapackage.json`).
