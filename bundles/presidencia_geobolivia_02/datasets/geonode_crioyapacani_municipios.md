---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacani - Municipios_ Bolivia"
description: "El mapa muestra los municipios que conforman la cuenca del río Yapacani. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/metadata.json"
    title: "Metadatos de geonode:crioyapacani_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacani - Municipios_ Bolivia"
    alt_label:
      - "geonode:crioyapacani_municipios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 845191
      sha256: "2e30657d9d6d04e003492b4f54b10e57e1f4a81f2c3e710078464227adfa6b97"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1928691
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147602
      sha256: "41dba00ffac14b1831f0653ed81a20f6ddf0768da14b3af8b012d4a91c723966"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.842758, -19.184727, -63.195713, -15.802008]
---

# Plan Director Cuenca Río Yapacani - Municipios_ Bolivia

El mapa muestra los municipios que conforman la cuenca del río Yapacani. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioyapacani_municipios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.842758, -19.184727, -63.195713, -15.802008]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioyapacani_municipios`).
[^metadata]: Metadatos de geonode:crioyapacani_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioyapacani_municipios/datapackage.json`).
