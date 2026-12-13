---
type: "Dataset"
title: "Plan Director Cuenca Río Azero, Chuquisaca (2020)"
description: "Información geoespacial de los 12 municipios que conforman la cuenca del río Azero. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/metadata.json"
    title: "Metadatos de geonode:crioazero_municipios_e87b481a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero, Chuquisaca (2020)"
    alt_label:
      - "geonode:crioazero_municipios_e87b481a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 203394
      sha256: "0c30122872b57910a89fccdb3c00eabbc406243aff742573b00e17f7935a54bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 518249
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65244
      sha256: "70cede2e8d569992373df7db06d3302c3a58aa70764cb7c60c7c2a2955b8d2b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.879914, -21.003653, -63.657603, -18.614996]
---

# Plan Director Cuenca Río Azero, Chuquisaca (2020)

Información geoespacial de los 12 municipios que conforman la cuenca del río Azero. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioazero_municipios_e87b481a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-64.879914, -21.003653, -63.657603, -18.614996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_municipios_e87b481a`).
[^metadata]: Metadatos de geonode:crioazero_municipios_e87b481a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_municipios_e87b481a/datapackage.json`).
