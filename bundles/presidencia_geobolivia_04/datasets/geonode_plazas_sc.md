---
type: "Dataset"
title: "Localización de parques_ plazas y áreas verdes del municipio Santa Cruz de la Sierra 2017"
description: "El mapa localiza los parques, plazas y áreas verdes que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, son lugares de recreación y esparcimiento para el público en general, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a ju…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/metadata.json"
    title: "Metadatos de geonode:plazas_sc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de parques_ plazas y áreas verdes del municipio Santa Cruz de la Sierra 2017"
    alt_label:
      - "geonode:plazas_sc"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4261
      sha256: "b47462568b6cee125f0c5a06fb2873314d43748ae555de3d1b1db7192630b41d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9006
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19389
      sha256: "8f18f3fb0f7215449e5db41a7236c82590cb5dfccaf170febc80e45046faf0d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.227142, -17.859285, -63.069935, -17.736036]
---

# Localización de parques_ plazas y áreas verdes del municipio Santa Cruz de la Sierra 2017

El mapa localiza los parques, plazas y áreas verdes que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, son lugares de recreación y esparcimiento para el público en general, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:plazas_sc`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-63.227142, -17.859285, -63.069935, -17.736036]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plazas_sc`).
[^metadata]: Metadatos de geonode:plazas_sc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_sc/datapackage.json`).
