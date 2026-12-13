---
type: "Dataset"
title: "Localización áreas Reservadas YPFB, Bolivia"
description: "Información geoespacial de la localización de Áreas Reservadas a favor de YPFB Corporación (99) con potencial hidrocarburífero para exploración de acuerdo al Decreto Supremo 2549. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscal…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/metadata.json"
    title: "Metadatos de geonode:areas_reservadas_4c2003fa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización áreas Reservadas YPFB, Bolivia"
    alt_label:
      - "geonode:areas_reservadas_4c2003fa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49152
      sha256: "dbb1586be17d2e20dcd40c5ba1789219f5036131c4db524cf51914aa45fb42a9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 130269
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50511
      sha256: "640218c657e12638ad27d188574d8ee7993a6664723e80c399eae6120c0741bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.528014, -22.694531, -57.901551, -10.720084]
---

# Localización áreas Reservadas YPFB, Bolivia

Información geoespacial de la localización de Áreas Reservadas a favor de YPFB Corporación (99) con potencial hidrocarburífero para exploración de acuerdo al Decreto Supremo 2549. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `geonode:areas_reservadas_4c2003fa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-69.528014, -22.694531, -57.901551, -10.720084]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areas_reservadas_4c2003fa`).
[^metadata]: Metadatos de geonode:areas_reservadas_4c2003fa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areas_reservadas_4c2003fa/datapackage.json`).
