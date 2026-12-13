---
type: "Dataset"
title: "Plan Director de la cuenca del río Pampa Huari — áreas forestales"
description: "Información geoespacial de las áreas forestales que existe en la cuenca del rió pampa Huari, clasificados según tipo; área forestal y áreas verdes urbano. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/metadata.json"
    title: "Metadatos de geonode:criopampahuari_forestal_4157debe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la cuenca del río Pampa Huari — áreas forestales"
    alt_label:
      - "geonode:criopampahuari_forestal_4157debe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32941
      sha256: "86ba851fd5fc8b72ac97634966bb73a48c77434acdd6e85217141bdc40ba7d88"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85252
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36983
      sha256: "0434fabd6ec28cd9e92b50e88f2d2470f2c6f1d0ed1fca91b2397f52a614f9f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.884817, -19.609129, -65.727059, -19.451251]
---

# Plan Director de la cuenca del río Pampa Huari — áreas forestales

Información geoespacial de las áreas forestales que existe en la cuenca del rió pampa Huari, clasificados según tipo; área forestal y áreas verdes urbano. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_forestal_4157debe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.884817, -19.609129, -65.727059, -19.451251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_forestal_4157debe`).
[^metadata]: Metadatos de geonode:criopampahuari_forestal_4157debe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_forestal_4157debe/datapackage.json`).
