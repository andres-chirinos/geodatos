---
type: "Dataset"
title: "Municipios declarados desastre082020"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/metadata.json"
    title: "Metadatos de geonode:municipios_declarados_desastre082020_b45c7606 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios declarados desastre082020"
    alt_label:
      - "geonode:municipios_declarados_desastre082020_b45c7606"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 401441
      sha256: "7ddd656b4d58974ff253f6e918319b3183bca7a02f756dfed0bdbea87f092f49"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 813016
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 67607
      sha256: "aa8e505d3782b554bc28783bbcffe5e645692a4b8c957b065dcee8cb6b796974"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.326035, -20.462883, -57.454434, -13.475739]
---

# Municipios declarados desastre082020

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_declarados_desastre082020_b45c7606`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-64.326035, -20.462883, -57.454434, -13.475739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_declarados_desastre082020_b45c7606`).
[^metadata]: Metadatos de geonode:municipios_declarados_desastre082020_b45c7606 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_declarados_desastre082020_b45c7606/datapackage.json`).
