---
type: "Dataset"
title: "Desertificación"
description: "El mapa presenta los niveles de degradación de los recursos de la tierra clasificado en seis clases que van de baja a grave."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/metadata.json"
    title: "Metadatos de infospie:layer_desertificacion_9c2wh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Desertificación"
    alt_label:
      - "infospie:layer_desertificacion_9c2wh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4711129
      sha256: "4f0f43131d62decf630f52b3e820ce5c425c6720081a528c27a0c8371e56a6ef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16235166
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 899695
      sha256: "191fda122fdfe849674335863887135c30300340e3f50e8ac363addcd57ca29f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.91797, -57.697823, -14.236492]
---

# Desertificación

El mapa presenta los niveles de degradación de los recursos de la tierra clasificado en seis clases que van de baja a grave.

## Ficha técnica

- **Capa original:** `infospie:layer_desertificacion_9c2wh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 557
- **Extensión WGS84:** `[-70.040303, -22.91797, -57.697823, -14.236492]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_desertificacion_9c2wh`).
[^metadata]: Metadatos de infospie:layer_desertificacion_9c2wh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_desertificacion_9c2wh/datapackage.json`).
