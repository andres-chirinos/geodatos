---
type: "Dataset"
title: "Ubicación de Retenes de Peaje y Pesaje en Bolivia (2015)"
description: "Información geográfica de las ubicaciones de los retenes de Peaje y Pesaje existentes actualmente en Bolivia (año 2015) asi como las condiciones en las que se encuentra."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/metadata.json"
    title: "Metadatos de geonode:vias_bolivia2015_7cc78564 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Retenes de Peaje y Pesaje en Bolivia (2015)"
    alt_label:
      - "geonode:vias_bolivia2015_7cc78564"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10105
      sha256: "6b88bbe82a423133b5b93ff4dd45155f53643cccfb37a651f29fd08769e62a6a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36214
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27768
      sha256: "09c4152edfcafc135d6c9e715bccb558de90e2d136ba589f0fb2128532e54b0a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005334, -22.726211, -57.880514, -11.010624]
---

# Ubicación de Retenes de Peaje y Pesaje en Bolivia (2015)

Información geográfica de las ubicaciones de los retenes de Peaje y Pesaje existentes actualmente en Bolivia (año 2015) asi como las condiciones en las que se encuentra.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia2015_7cc78564`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 134
- **Extensión WGS84:** `[-69.005334, -22.726211, -57.880514, -11.010624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia2015_7cc78564`).
[^metadata]: Metadatos de geonode:vias_bolivia2015_7cc78564 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia2015_7cc78564/datapackage.json`).
