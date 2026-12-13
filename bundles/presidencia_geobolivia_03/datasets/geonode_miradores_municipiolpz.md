---
type: "Dataset"
title: "Mapa Miradores de la Ciudad de La Paz, Bolivia 2019"
description: "El mapa muestra la localización de los miradores en la ciudad de La Paz, lugares a una determinada altura donde la población puede observar los paisajes geográficos paceños, información obtenida Gobierno Autónomo Municipal de La Paz a julio 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/metadata.json"
    title: "Metadatos de geonode:miradores_municipiolpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Miradores de la Ciudad de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:miradores_municipiolpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5769
      sha256: "10d3f8d09b2b1f3a4f910f2483df4d5076939cf973d5d9a1d93e3d7d50db9048"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11785
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20344
      sha256: "cf4f85218c119f271ca6883549cf98a95b147c3dbe21d8c42ecf89b013b1bb2f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169459, -16.566849, -68.056467, -16.467255]
---

# Mapa Miradores de la Ciudad de La Paz, Bolivia 2019

El mapa muestra la localización de los miradores en la ciudad de La Paz, lugares a una determinada altura donde la población puede observar los paisajes geográficos paceños, información obtenida Gobierno Autónomo Municipal de La Paz a julio 2019.

## Ficha técnica

- **Capa original:** `geonode:miradores_municipiolpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-68.169459, -16.566849, -68.056467, -16.467255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miradores_municipiolpz`).
[^metadata]: Metadatos de geonode:miradores_municipiolpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miradores_municipiolpz/datapackage.json`).
