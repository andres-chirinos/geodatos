---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Fisiografía_ Bolivia"
description: "El mapa muestra la descripción fisiográfica que existe en la Cuenca del Río Grande, compuesta de montañas, serranías, colinas, llanuras, planicies. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/metadata.json"
    title: "Metadatos de geonode:criogrande_fisiografia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Fisiografía_ Bolivia"
    alt_label:
      - "geonode:criogrande_fisiografia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2047786
      sha256: "c422227e176e6ba9bb253594773a840f73433a75dbf2a681f6f63c8ab0823796"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4554405
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 322586
      sha256: "df720f255acc7acd6fa5493fe50ca42c17f1ff3099285cdf1989cac5be916afd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director de la Cuenca Río Grande - Fisiografía_ Bolivia

El mapa muestra la descripción fisiográfica que existe en la Cuenca del Río Grande, compuesta de montañas, serranías, colinas, llanuras, planicies. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_fisiografia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criogrande_fisiografia`).
[^metadata]: Metadatos de geonode:criogrande_fisiografia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criogrande_fisiografia/datapackage.json`).
