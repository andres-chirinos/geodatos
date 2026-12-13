---
type: "Dataset"
title: "Zanahoria"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/metadata.json"
    title: "Metadatos de geonode:zanahoria_4645c20f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zanahoria"
    alt_label:
      - "geonode:zanahoria_4645c20f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1087480
      sha256: "10196878fb67389c7c595ef500edcfe67a31c5b576e6761f992f93e40692fb82"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2334489
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 128880
      sha256: "74b7b2f2ce6c2a5d7577d45e9ca9f9e26d2e3014b13802b1b136127c1cbba6eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.142544, -22.085538, -63.485336, -16.754783]
---

# Zanahoria

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:zanahoria_4645c20f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-69.142544, -22.085538, -63.485336, -16.754783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_zanahoria_4645c20f`).
[^metadata]: Metadatos de geonode:zanahoria_4645c20f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_zanahoria_4645c20f/datapackage.json`).
