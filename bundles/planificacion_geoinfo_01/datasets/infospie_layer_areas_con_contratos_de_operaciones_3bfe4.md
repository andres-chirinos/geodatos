---
type: "Dataset"
title: "Áreas con contratos de operaciones"
description: "El mapa presenta zonas donde se han otorgado contratos a empresas petroleras y gasíferas para llevar a cabo actividades de exploración y explotación de recursos hidrocarburíferos en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/metadata.json"
    title: "Metadatos de infospie:layer_areas_con_contratos_de_operaciones_3bfe4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas con contratos de operaciones"
    alt_label:
      - "infospie:layer_areas_con_contratos_de_operaciones_3bfe4"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121308
      sha256: "9fbe3e979e3a83f9077e6904a7ef3bcbd51bdc6e8151e705202fa19948b686f7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 499663
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66642
      sha256: "fd0657a34db0699032678a2c5547bb44b4c9ed909ea5206113271983261eec1b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.398766, -22.727745, -62.812485, -14.247956]
---

# Áreas con contratos de operaciones

El mapa presenta zonas donde se han otorgado contratos a empresas petroleras y gasíferas para llevar a cabo actividades de exploración y explotación de recursos hidrocarburíferos en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_areas_con_contratos_de_operaciones_3bfe4`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 124
- **Extensión WGS84:** `[-68.398766, -22.727745, -62.812485, -14.247956]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_contratos_de_operaciones_3bfe4`).
[^metadata]: Metadatos de infospie:layer_areas_con_contratos_de_operaciones_3bfe4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_contratos_de_operaciones_3bfe4/datapackage.json`).
