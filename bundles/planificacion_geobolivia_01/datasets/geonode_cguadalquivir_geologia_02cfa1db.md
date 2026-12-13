---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Fisiografia, Bolivia"
description: "Muestra la georreferenciación e información de unidades fisiográficas del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_geologia_02cfa1db en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Fisiografia, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_geologia_02cfa1db"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 145570
      sha256: "f1c1969ecff01067d914e76566f1cae0905abe571586c6f276df1497275830d6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 399712
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108039
      sha256: "d8dad73e50b54bb4055630b20348dcb0ac4fe6e1816776176c08a80fbe6f4c7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.051032, -22.062101, -64.402476, -21.213589]
---

# Plan Director de la Cuenca Río Guadalquivir - Fisiografia, Bolivia

Muestra la georreferenciación e información de unidades fisiográficas del Plan Director de la Cuenca del Río Guadalquivir. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_geologia_02cfa1db`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.051032, -22.062101, -64.402476, -21.213589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_geologia_02cfa1db`).
[^metadata]: Metadatos de geonode:cguadalquivir_geologia_02cfa1db en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_geologia_02cfa1db/datapackage.json`).
