---
type: "Dataset"
title: "Rutas de recolección de basura en el municipio de Cochabamba - PTDI"
description: "El mapa muestra las rutas para la recolección de residuos sólidos en el municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/metadata.json"
    title: "Metadatos de infospie:layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de recolección de basura en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 329651
      sha256: "0a1f2a71d8540862d93339fc47e61a7a165b7133960dcde875de01a861f646d8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 890511
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 199735
      sha256: "53832292b49cecfab43ed61c3dc7bd45da25bebc80dbae2c2dbb6f044e3cd9d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.253925, -17.502529, -66.086824, -17.328468]
---

# Rutas de recolección de basura en el municipio de Cochabamba - PTDI

El mapa muestra las rutas para la recolección de residuos sólidos en el municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 320
- **Extensión WGS84:** `[-66.253925, -17.502529, -66.086824, -17.328468]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_rutas_de_recoleccion_de_basura_en_72b8c79e9174`).
[^metadata]: Metadatos de infospie:layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_rutas_de_recoleccion_de_basura_en_el_municipio_de_ngdwd/datapackage.json`).
