---
type: "Dataset"
title: "Mapa de los cuerpos de agua en Bolivia"
description: "El mapa nos muestra la ubicación y extensión sobre los cuerpos de agua en el territorio de Bolivia, para así conocer la importancia en cuanto a los recursos hídricos que existen en nuestro país para poder tener conocimiento sobre los cuerpos de agua y poder tener reservorios para la demanda cresien…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/metadata.json"
    title: "Metadatos de geonode:cuerpos_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de los cuerpos de agua en Bolivia"
    alt_label:
      - "geonode:cuerpos_agua"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1376970
      sha256: "64bb0c95ebe95ddf8a163d8cd2908bf2ac8caa18f8cfd75dca2ee872ddd97298"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2982314
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 337371
      sha256: "95d723198f3503973a2395a6ab2569192af65943bcbf67aee7a5f2d5f5daafcb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034967, -22.873441, -57.517526, -9.664261]
---

# Mapa de los cuerpos de agua en Bolivia

El mapa nos muestra la ubicación y extensión sobre los cuerpos de agua en el territorio de Bolivia, para así conocer la importancia en cuanto a los recursos hídricos que existen en nuestro país para poder tener conocimiento sobre los cuerpos de agua y poder tener reservorios para la demanda cresiente que existe por este vital recurso

## Ficha técnica

- **Capa original:** `geonode:cuerpos_agua`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1088
- **Extensión WGS84:** `[-70.034967, -22.873441, -57.517526, -9.664261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuerpos_agua`).
[^metadata]: Metadatos de geonode:cuerpos_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuerpos_agua/datapackage.json`).
