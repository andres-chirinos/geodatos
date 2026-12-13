---
type: "Dataset"
title: "Vías férreas de Bolivia (2002)"
description: "Información geoespacial de la red ferroviaria, que fue obtenida a partir de datos proporcionados por la Empresa Nacional de Ferrocarriles (ENFE, 1996), el Viceministerio de Transportes y Comunicaciones así como el Proyecto ZONISIG. en este marco, el sistema ferroviario está compuesto por dos subsis…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/metadata.json"
    title: "Metadatos de geonode:viaferro_6077adf4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías férreas de Bolivia (2002)"
    alt_label:
      - "geonode:viaferro_6077adf4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22558
      sha256: "8f0bf2c3ac60d7839f431e7a45b754fc0dbc45a8ca20328ed3b55d92e0664797"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42694
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28366
      sha256: "f4e596799f20f9347e496e2092b820de66d48a87ddde7e06dea468b87cd34dff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.46896, -22.235693, -57.667005, -16.494611]
---

# Vías férreas de Bolivia (2002)

Información geoespacial de la red ferroviaria, que fue obtenida a partir de datos proporcionados por la Empresa Nacional de Ferrocarriles (ENFE, 1996), el Viceministerio de Transportes y Comunicaciones así como el Proyecto ZONISIG. en este marco, el sistema ferroviario está compuesto por dos subsistemas: El subsistema de la Red Andina y el de la Red Oriental con 2.082 y 1.383 Km. de extensión respectivamente. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo

## Ficha técnica

- **Capa original:** `geonode:viaferro_6077adf4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.46896, -22.235693, -57.667005, -16.494611]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viaferro_6077adf4`).
[^metadata]: Metadatos de geonode:viaferro_6077adf4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viaferro_6077adf4/datapackage.json`).
