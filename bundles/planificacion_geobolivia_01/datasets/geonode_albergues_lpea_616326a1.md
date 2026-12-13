---
type: "Dataset"
title: "Albergues de las ciudades de La Paz y El Alto (2011)"
description: "Ubicación geográfica de los campos deportivos y de las casas comunales que son utilizadas como albergues en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/metadata.json"
    title: "Metadatos de geonode:albergues_lpea_616326a1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Albergues de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:albergues_lpea_616326a1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25615
      sha256: "c4e73b9285fbace6f5ad6b007e54b9851afcf0f64082b877ff09e15f00f47907"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 164796
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39607
      sha256: "ba8dd9a5924b20f381e3c5efac7a6dc4c4a34a0b9f92b7481ec0d2217334b790"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.243811, -16.594024, -68.029908, -16.441929]
---

# Albergues de las ciudades de La Paz y El Alto (2011)

Ubicación geográfica de los campos deportivos y de las casas comunales que son utilizadas como albergues en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:albergues_lpea_616326a1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 381
- **Extensión WGS84:** `[-68.243811, -16.594024, -68.029908, -16.441929]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_albergues_lpea_616326a1`).
[^metadata]: Metadatos de geonode:albergues_lpea_616326a1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_albergues_lpea_616326a1/datapackage.json`).
