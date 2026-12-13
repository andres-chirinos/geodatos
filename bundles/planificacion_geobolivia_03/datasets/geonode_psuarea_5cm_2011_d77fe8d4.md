---
type: "Dataset"
title: "Mosaico de fotografías aéreas Puerto Suarez - Santa Cruz (2011)"
description: "Cobertura de fotografías aéreas del sector urbano y alrededores del Municipio de Puerto Suarez, Provincia German Busch del Departamento de Santa Cruz, capturadas en el año 2011 por vuelo aerofotogramétrico con una resolución espacial de 5 centímetros. Elaborado por el Servicio Nacional de Aerofotog…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/metadata.json"
    title: "Metadatos de geonode:psuarea_5cm_2011_d77fe8d4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografías aéreas Puerto Suarez - Santa Cruz (2011)"
    alt_label:
      - "geonode:psuarea_5cm_2011_d77fe8d4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6838
      sha256: "be78dc64453c6b427a3bf76b993fb0969ba201ca632fc11cc7cc9d3189346ca8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28345
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22388
      sha256: "a69703dea7c3a01ea6c34feb4d8d97ec257d37257b68a36ae7bf283a457f99d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.827778, -19.006486, -57.739386, -18.949619]
---

# Mosaico de fotografías aéreas Puerto Suarez - Santa Cruz (2011)

Cobertura de fotografías aéreas del sector urbano y alrededores del Municipio de Puerto Suarez, Provincia German Busch del Departamento de Santa Cruz, capturadas en el año 2011 por vuelo aerofotogramétrico con una resolución espacial de 5 centímetros. Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:psuarea_5cm_2011_d77fe8d4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-57.827778, -19.006486, -57.739386, -18.949619]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_psuarea_5cm_2011_d77fe8d4`).
[^metadata]: Metadatos de geonode:psuarea_5cm_2011_d77fe8d4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_psuarea_5cm_2011_d77fe8d4/datapackage.json`).
