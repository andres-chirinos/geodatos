---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Suelos, Bolivia"
description: "Información geoespacial de los tipos de suelos de la cuenca del río Pampa según clasificación de la FAO correspondiente a ZONISIG 2009, Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/metadata.json"
    title: "Metadatos de geonode:criopampahuari_suelo_dca05e96 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Suelos, Bolivia"
    alt_label:
      - "geonode:criopampahuari_suelo_dca05e96"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77757
      sha256: "57eeb750ec0e472c2dae67e5387f102a36a05bf4e56f5f11490918be8428b421"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 229344
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81276
      sha256: "48ffb243bc80c95d50435388427c89c0aaa8d0abdfbf134de43466d1504c3efb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari - Suelos, Bolivia

Información geoespacial de los tipos de suelos de la cuenca del río Pampa según clasificación de la FAO correspondiente a ZONISIG 2009, Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_suelo_dca05e96`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criopampahuari_suelo_dca05e96`).
[^metadata]: Metadatos de geonode:criopampahuari_suelo_dca05e96 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criopampahuari_suelo_dca05e96/datapackage.json`).
