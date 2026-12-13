---
type: "Dataset"
title: "Aspectos Socioeconómicos del departamento de La Paz"
description: "La presente capa contiene en sus campos información referida a la situación Socioeconómica del Departamento disgregada por municipios. Nos permite generar una serie de distintos análisis, como carga poblacional, niveles de desarrollo municipal y vulnerabilidades a ciertos fenómenos efecto del cambi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/metadata.json"
    title: "Metadatos de geonode:nbi_lp_713db531 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aspectos Socioeconómicos del departamento de La Paz"
    alt_label:
      - "geonode:nbi_lp_713db531"
      - "geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1455220
      sha256: "f10adc67990b099cac15b71317f40e49991346a79161434a1f2e941772c5128b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4977515
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 231531
      sha256: "11c685d74d7d1fcef899c410c327bbb64d98765b4f294ac3774be2b9be61681b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -18.053321, -66.732113, -11.857086]
---

# Aspectos Socioeconómicos del departamento de La Paz

La presente capa contiene en sus campos información referida a la situación Socioeconómica del Departamento disgregada por municipios. Nos permite generar una serie de distintos análisis, como carga poblacional, niveles de desarrollo municipal y vulnerabilidades a ciertos fenómenos efecto del cambio climático

## Ficha técnica

- **Capa original:** `geonode:nbi_lp_713db531`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-69.644827, -18.053321, -66.732113, -11.857086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_nbi_lp_713db531`).
[^metadata]: Metadatos de geonode:nbi_lp_713db531 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_nbi_lp_713db531/datapackage.json`).
