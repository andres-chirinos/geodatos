---
type: "Dataset"
title: "Poblaciones en la Red Vial Fundamental de Bolivia"
description: "La presente capa fue elaborada por la Administradora Boliviana de carreteras y tiene como objetivo, visualizar las ciudades pricipales, ciudades intermedias,pueblos, comunidaes mas importantes que se encuentran en la Red Vial Fundamental de Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/metadata.json"
    title: "Metadatos de geonode:poblaciones_interm_ddbf57ea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Poblaciones en la Red Vial Fundamental de Bolivia"
    alt_label:
      - "geonode:poblaciones_interm_ddbf57ea"
      - "geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20420
      sha256: "faea333228b4324768aa9508f88a2f4b2260d917ad7ab9804f474eb564ab385f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 68946
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39185
      sha256: "2c551d1c3fda554e3cb7b3b86bce66b45eb8a331e34cdf4de5bba555606ae110"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594858, -22.729254, -57.709297, -10.823255]
---

# Poblaciones en la Red Vial Fundamental de Bolivia

La presente capa fue elaborada por la Administradora Boliviana de carreteras y tiene como objetivo, visualizar las ciudades pricipales, ciudades intermedias,pueblos, comunidaes mas importantes que se encuentran en la Red Vial Fundamental de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:poblaciones_interm_ddbf57ea`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 250
- **Extensión WGS84:** `[-69.594858, -22.729254, -57.709297, -10.823255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_poblaciones_interm_ddbf57ea`).
[^metadata]: Metadatos de geonode:poblaciones_interm_ddbf57ea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_poblaciones_interm_ddbf57ea/datapackage.json`).
