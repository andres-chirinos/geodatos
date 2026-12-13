---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Subcuencas_ Bolivia"
description: "El mapa muestra las Subcuencas del Plan Director del Río Grande, delimitación de cuencas realizadas según la metodología Pfafstetter. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/metadata.json"
    title: "Metadatos de geonode:criogrande_subcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Subcuencas_ Bolivia"
    alt_label:
      - "geonode:criogrande_subcuencas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3426098
      sha256: "449217802c2afdc2b53a25ff15593fe3de44be57479b7dfe95433ddd6017eb11"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6951075
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 305560
      sha256: "d82716e0a425b701ee1649592aaeacc01660c182d8918e90b00e534b4d57fbc2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director de la Cuenca Río Grande - Subcuencas_ Bolivia

El mapa muestra las Subcuencas del Plan Director del Río Grande, delimitación de cuencas realizadas según la metodología Pfafstetter. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_subcuencas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_subcuencas`).
[^metadata]: Metadatos de geonode:criogrande_subcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_subcuencas/datapackage.json`).
