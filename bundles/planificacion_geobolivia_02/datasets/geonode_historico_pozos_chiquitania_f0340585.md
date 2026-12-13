---
type: "Dataset"
title: "Pozos Históricos Chiquitania, Bolivia (2020)"
description: "Información geoespacial de la localización de los pozos históricos que se encuentran en la región de la Chiquitania del oriente boliviano, información obtenida del Viceministerio de Defensa Civil septiembre 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/metadata.json"
    title: "Metadatos de geonode:historico_pozos_chiquitania_f0340585 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos Históricos Chiquitania, Bolivia (2020)"
    alt_label:
      - "geonode:historico_pozos_chiquitania_f0340585"
      - "geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24749
      sha256: "20d1f0bb3c5f8a7a04ba248dc69b0b49300948f27597b96200783ef9fc5aeee7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 107342
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45397
      sha256: "2e775ad93af97b3d212105af31e4463fa2da18c37efcb7cbcf20d3262e5499ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.95766, -20.26126, -57.75248, -15.13544]
---

# Pozos Históricos Chiquitania, Bolivia (2020)

Información geoespacial de la localización de los pozos históricos que se encuentran en la región de la Chiquitania del oriente boliviano, información obtenida del Viceministerio de Defensa Civil septiembre 2020.

## Ficha técnica

- **Capa original:** `geonode:historico_pozos_chiquitania_f0340585`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 224
- **Extensión WGS84:** `[-64.95766, -20.26126, -57.75248, -15.13544]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_historico_pozos_chiquitania_f0340585`).
[^metadata]: Metadatos de geonode:historico_pozos_chiquitania_f0340585 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_historico_pozos_chiquitania_f0340585/datapackage.json`).
