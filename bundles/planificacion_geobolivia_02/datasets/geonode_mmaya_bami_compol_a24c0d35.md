---
type: "Dataset"
title: "Comunidades del ANMI Puerto Rico (Polígonos)- GAM Puerto Rico"
description: "Información geográfica (polígonos) de las comunidades que se encuentran al interior del Área Natural de Manejo Integrado \"Bosque Amazónico de Manejo Integral Puerto Rico\", ubicadas en el municipio de Puerto Rico del departamento de Pando."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/metadata.json"
    title: "Metadatos de geonode:mmaya_bami_compol_a24c0d35 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades del ANMI Puerto Rico (Polígonos)- GAM Puerto Rico"
    alt_label:
      - "geonode:mmaya_bami_compol_a24c0d35"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87897
      sha256: "242f6d59345aeca469ae9738973f323e2b5d3beba3b02ae9558686ee6b335ecd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 247190
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67102
      sha256: "aeb69939a3fc86761986f50f2447e75baaece416c31c73d9c039eb8942daa82f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.588115, -11.391724, -66.995341, -10.990465]
---

# Comunidades del ANMI Puerto Rico (Polígonos)- GAM Puerto Rico

Información geográfica (polígonos) de las comunidades que se encuentran al interior del Área Natural de Manejo Integrado "Bosque Amazónico de Manejo Integral Puerto Rico", ubicadas en el municipio de Puerto Rico del departamento de Pando.

## Ficha técnica

- **Capa original:** `geonode:mmaya_bami_compol_a24c0d35`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 104
- **Extensión WGS84:** `[-67.588115, -11.391724, -66.995341, -10.990465]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_bami_compol_a24c0d35`).
[^metadata]: Metadatos de geonode:mmaya_bami_compol_a24c0d35 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_bami_compol_a24c0d35/datapackage.json`).
