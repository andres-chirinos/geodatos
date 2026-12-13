---
type: "Dataset"
title: "Líneas de Transporte de Carrys del Municipio de La Paz"
description: "Información de las líneas de transporte de la modalidad de transporte denominados “Carrys”, está presente en el Municipio de La Paz, Llegando a zonas centrales como así también brindando servicio a otras zonas en específico (Ej. Bolognia, Sopocachi). Elaborado por Oficialía Mayor de Planificación p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/metadata.json"
    title: "Metadatos de geonode:lineas_carryswgs84_278abb5f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Líneas de Transporte de Carrys del Municipio de La Paz"
    alt_label:
      - "geonode:lineas_carryswgs84_278abb5f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 477709
      sha256: "e8fb7deee7635008cfe1b0c3b85abfd8e4dded876246d177fd5e226565fec850"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1263046
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 204098
      sha256: "08b855c46afcbb568ec183daa47546f08d702f5383ee45dcff6478ef8a19a3cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171023, -16.568479, -68.048906, -16.452314]
---

# Líneas de Transporte de Carrys del Municipio de La Paz

Información de las líneas de transporte de la modalidad de transporte denominados “Carrys”, está presente en el Municipio de La Paz, Llegando a zonas centrales como así también brindando servicio a otras zonas en específico (Ej. Bolognia, Sopocachi). Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_carryswgs84_278abb5f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 143
- **Extensión WGS84:** `[-68.171023, -16.568479, -68.048906, -16.452314]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_carryswgs84_278abb5f`).
[^metadata]: Metadatos de geonode:lineas_carryswgs84_278abb5f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_carryswgs84_278abb5f/datapackage.json`).
