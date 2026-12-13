---
type: "Dataset"
title: "Estaciones hidrologicas de 4to orden Bolivia_ 2014"
description: "Esta información presenta la ubicación de estaciones hidrológicas de cuarto orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/metadata.json"
    title: "Metadatos de geonode:4toorden_hidro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones hidrologicas de 4to orden Bolivia_ 2014"
    alt_label:
      - "geonode:4toorden_hidro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5305
      sha256: "28a1ac2a78c603606e441eec1fdf5340ffb7a06479544a5e4af233b5f88808e7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8070
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20393
      sha256: "435330a370d5f4d63fc20c1847707a58aa43e176fefb835cb648b2c642b43876"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.1536, -21.4347, -57.5072, -10.3886]
---

# Estaciones hidrologicas de 4to orden Bolivia_ 2014

Esta información presenta la ubicación de estaciones hidrológicas de cuarto orden distribuidas en territorio nacional. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:4toorden_hidro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.1536, -21.4347, -57.5072, -10.3886]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_4toorden_hidro`).
[^metadata]: Metadatos de geonode:4toorden_hidro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_4toorden_hidro/datapackage.json`).
