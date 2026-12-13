---
type: "Dataset"
title: "Municipios de Bolivia (1997)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/metadata.json"
    title: "Metadatos de geonode:layer_314_municipios_1997_036b7254 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios de Bolivia (1997)"
    alt_label:
      - "geonode:layer_314_municipios_1997_036b7254"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8048298
      sha256: "c0bcf6fbfebc8f1d68945ad23927a7212341114eb0cde7c2138e746afe4f96c1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48870870
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1998125
      sha256: "12218a4a3f849c99961d856c27e811b63822574e39f83b9281d922876adc0745"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643758, -22.903359, -57.453443, -9.666254]
---

# Municipios de Bolivia (1997)

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_314_municipios_1997_036b7254`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 628
- **Extensión WGS84:** `[-69.643758, -22.903359, -57.453443, -9.666254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_314_municipios_1997_036b7254`).
[^metadata]: Metadatos de geonode:layer_314_municipios_1997_036b7254 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_314_municipios_1997_036b7254/datapackage.json`).
