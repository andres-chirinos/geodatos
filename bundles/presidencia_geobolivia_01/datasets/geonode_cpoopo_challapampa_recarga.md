---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Challapampa Sector de Recarga 1_ Bolivia"
description: "El mapa muestra el sector de la recarga 1, en la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/metadata.json"
    title: "Metadatos de geonode:cpoopo_challapampa_recarga en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Challapampa Sector de Recarga 1_ Bolivia"
    alt_label:
      - "geonode:cpoopo_challapampa_recarga"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44110
      sha256: "bd97c8cb066318eae8463928b30105c207abd384fc34ef8ab1003def894782c3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 171866
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33701
      sha256: "5309ccf3c4d7c16a6a77eb6fce867d0a3f3ff88fcb01f72b9805e584b993b9f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.07977, -17.838087, -66.900258, -17.53452]
---

# Plan Director Cuenca Lago Poopó - Challapampa Sector de Recarga 1_ Bolivia

El mapa muestra el sector de la recarga 1, en la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_challapampa_recarga`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.07977, -17.838087, -66.900258, -17.53452]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_challapampa_recarga`).
[^metadata]: Metadatos de geonode:cpoopo_challapampa_recarga en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_challapampa_recarga/datapackage.json`).
