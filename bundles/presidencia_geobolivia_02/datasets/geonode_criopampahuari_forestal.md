---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Áreas Forestales_ Bolivia"
description: "El mapa muestra las áreas forestales que existe en la cuenca del rió pampa Huari, clasificados según tipo; área forestal y áreas verdes urbano. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/metadata.json"
    title: "Metadatos de geonode:criopampahuari_forestal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Áreas Forestales_ Bolivia"
    alt_label:
      - "geonode:criopampahuari_forestal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42450
      sha256: "718363ba1a23b95f080d2daa5ed73618a62988ee516390487ed51c825aa9771c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85214
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36937
      sha256: "f82653f3491c8b9304d8a4ce4253f87a3adeb5259f1216b30583ec1feda4b176"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.884817, -19.609129, -65.727059, -19.451251]
---

# Plan Director Cuenca Río Pampa Huari - Áreas Forestales_ Bolivia

El mapa muestra las áreas forestales que existe en la cuenca del rió pampa Huari, clasificados según tipo; área forestal y áreas verdes urbano. Información obtenida del Viceministerio de Recursos Hídricos y Riego a febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criopampahuari_forestal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.884817, -19.609129, -65.727059, -19.451251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criopampahuari_forestal`).
[^metadata]: Metadatos de geonode:criopampahuari_forestal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criopampahuari_forestal/datapackage.json`).
