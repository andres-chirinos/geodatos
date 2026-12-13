---
type: "Dataset"
title: "Plan Director Cuenca Río Arque y Tapacarí - Municipios_ Bolivia"
description: "El mapa muestra los 12 municipios que conforman la cuenca del río Arque y Tapacarí. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/metadata.json"
    title: "Metadatos de geonode:crioarque_tapacari_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Arque y Tapacarí - Municipios_ Bolivia"
    alt_label:
      - "geonode:crioarque_tapacari_municipios"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 180900
      sha256: "23f29f99d37f03cf28e4ff5098a61b4621439cadea36dc50bb83463ca5c1a0f0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 435173
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73304
      sha256: "43d605962c15241e6f22d999bb32bb55f911247b4471a04ecbda9ee8d68d8383"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.205576, -18.616232, -65.618746, -16.829722]
---

# Plan Director Cuenca Río Arque y Tapacarí - Municipios_ Bolivia

El mapa muestra los 12 municipios que conforman la cuenca del río Arque y Tapacarí. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioarque_tapacari_municipios`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-67.205576, -18.616232, -65.618746, -16.829722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioarque_tapacari_municipios`).
[^metadata]: Metadatos de geonode:crioarque_tapacari_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioarque_tapacari_municipios/datapackage.json`).
