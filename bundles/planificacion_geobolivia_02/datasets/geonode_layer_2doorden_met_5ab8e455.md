---
type: "Dataset"
title: "Red hidrográfica metropolitana de segundo orden"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/metadata.json"
    title: "Metadatos de geonode:layer_2doorden_met_5ab8e455 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red hidrográfica metropolitana de segundo orden"
    alt_label:
      - "geonode:layer_2doorden_met_5ab8e455"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4407
      sha256: "3e6820d9fd3245c4f3e9da489a8bdaf284d270e2ef1f66c384ed9739e885d6fe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4259
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20080
      sha256: "418dde5f983f9a6fd1fa9262b2883a8130b0239f6fcb5da3537e669922b874e0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.9722, -21.4347, -64.3878, -16.1267]
---

# Red hidrográfica metropolitana de segundo orden

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_2doorden_met_5ab8e455`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.9722, -21.4347, -64.3878, -16.1267]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_2doorden_met_5ab8e455`).
[^metadata]: Metadatos de geonode:layer_2doorden_met_5ab8e455 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_2doorden_met_5ab8e455/datapackage.json`).
