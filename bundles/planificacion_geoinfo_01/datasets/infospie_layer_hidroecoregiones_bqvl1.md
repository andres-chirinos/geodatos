---
type: "Dataset"
title: "Hidroecoregiones"
description: "El mapa presenta las unidades de hidroecoregiones existentes en territorio nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/metadata.json"
    title: "Metadatos de infospie:layer_hidroecoregiones_bqvl1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hidroecoregiones"
    alt_label:
      - "infospie:layer_hidroecoregiones_bqvl1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9618343
      sha256: "30c59be9677d77a39eec1c6aeb154557bb574f1c87e905ee78f941c85e6b7db4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33030674
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2478168
      sha256: "ee988c79f7256aac33d3778b2f53f0ce670f4a5b414da193bbe490e1d370a397"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.035251, -22.906851, -57.454848, -9.669756]
---

# Hidroecoregiones

El mapa presenta las unidades de hidroecoregiones existentes en territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_hidroecoregiones_bqvl1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1627
- **Extensión WGS84:** `[-70.035251, -22.906851, -57.454848, -9.669756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_hidroecoregiones_bqvl1`).
[^metadata]: Metadatos de infospie:layer_hidroecoregiones_bqvl1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_hidroecoregiones_bqvl1/datapackage.json`).
