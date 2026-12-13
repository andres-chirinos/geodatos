---
type: "Dataset"
title: "Mapa de condición etnico - linguistico por comunidades, 2001"
description: "Indicadores de condición étnico-lingüística por comunidad según el método Molina y Albó (2006), y Albó y Romero (2009), en base a los datos del Censo Nacional de Población y Vivienda de 2001. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/metadata.json"
    title: "Metadatos de geonode:cel_6cl_nw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de condición etnico - linguistico por comunidades, 2001"
    alt_label:
      - "geonode:cel_6cl_nw"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9709284
      sha256: "f99184e4bc1b1e0a790d6fb1b380473d382d810db5aab3e3918a97d02fb71643"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39910461
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5295828
      sha256: "66f534be29c0bc1017e6155a88b5f789a425bf4a2ab56d1ddbf8b41b77209693"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Mapa de condición etnico - linguistico por comunidades, 2001

Indicadores de condición étnico-lingüística por comunidad según el método Molina y Albó (2006), y Albó y Romero (2009), en base a los datos del Censo Nacional de Población y Vivienda de 2001. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:cel_6cl_nw`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cel_6cl_nw`).
[^metadata]: Metadatos de geonode:cel_6cl_nw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cel_6cl_nw/datapackage.json`).
