---
type: "Dataset"
title: "Ilexpseudoebenacea"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/metadata.json"
    title: "Metadatos de geonode:ilexpseudoebenacea_f9c42548 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ilexpseudoebenacea"
    alt_label:
      - "geonode:ilexpseudoebenacea_f9c42548"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4356
      sha256: "6cd5daab8206d443a4f32b9407625c7f2cef86459c4dd3b394bc2f23a40b031e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48571
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28970
      sha256: "546d49d070dfcf1510b9fda6ea807374ef75af500a966a6409139c3d6c67314a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.933327, -16.599998, -67.424994, -16.183331]
---

# Ilexpseudoebenacea

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:ilexpseudoebenacea_f9c42548`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-67.933327, -16.599998, -67.424994, -16.183331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ilexpseudoebenacea_f9c42548`).
[^metadata]: Metadatos de geonode:ilexpseudoebenacea_f9c42548 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ilexpseudoebenacea_f9c42548/datapackage.json`).
