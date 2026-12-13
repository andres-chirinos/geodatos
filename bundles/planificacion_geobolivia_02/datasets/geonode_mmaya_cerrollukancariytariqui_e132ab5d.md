---
type: "Dataset"
title: "Cerros Llucancari y Taraqui - GAM La Paz"
description: "Información geográfica de los Cerros Llucancari y Taraqui, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/metadata.json"
    title: "Metadatos de geonode:mmaya_cerrollukancariytariqui_e132ab5d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cerros Llucancari y Taraqui - GAM La Paz"
    alt_label:
      - "geonode:mmaya_cerrollukancariytariqui_e132ab5d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5469
      sha256: "c6f9afa934b31bdd65e417196963a644d28d0c441555576ef07f3cb0686c3407"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1595
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17026
      sha256: "42247fd7ea936e7dd4084e49e2ce6be0cd82467c95d4ba974139c78062872ca4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.104142, -16.590298, -68.089545, -16.577601]
---

# Cerros Llucancari y Taraqui - GAM La Paz

Información geográfica de los Cerros Llucancari y Taraqui, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cerrollukancariytariqui_e132ab5d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.104142, -16.590298, -68.089545, -16.577601]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerrollukancariytariqui_e132ab5d`).
[^metadata]: Metadatos de geonode:mmaya_cerrollukancariytariqui_e132ab5d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerrollukancariytariqui_e132ab5d/datapackage.json`).
