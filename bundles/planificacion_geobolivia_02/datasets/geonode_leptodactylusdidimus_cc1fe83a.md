---
type: "Dataset"
title: "Leptodactylusdidimus"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/metadata.json"
    title: "Metadatos de geonode:leptodactylusdidimus_cc1fe83a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Leptodactylusdidimus"
    alt_label:
      - "geonode:leptodactylusdidimus_cc1fe83a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15985
      sha256: "85d5fe7df4365309d076b06f2c3ddc08c03f4a849e717d28a064bf325426c1cb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 304420
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26509
      sha256: "7f0aef9e50207d6ba97487a815a6641e1f67f6121b4e0dc65d030c4559a48fb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.358328, -18.441665, -62.549994, -10.516664]
---

# Leptodactylusdidimus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:leptodactylusdidimus_cc1fe83a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-73.358328, -18.441665, -62.549994, -10.516664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_leptodactylusdidimus_cc1fe83a`).
[^metadata]: Metadatos de geonode:leptodactylusdidimus_cc1fe83a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_leptodactylusdidimus_cc1fe83a/datapackage.json`).
