---
type: "Dataset"
title: "Aeropuertos"
description: "Capa vectorial infraestructura:Aeropuertos de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdpyep_sitap"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/metadata.json"
    title: "Metadatos de infraestructura:Aeropuertos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-23T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aeropuertos"
    alt_label:
      - "infraestructura:Aeropuertos"
      - "geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4423
      sha256: "d4da82322885fc7f24b3779d5632236833895221b9df687cf81170930ada9571"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6876
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20364
      sha256: "896fec08b560bb4abd489294155b237572eec6678402fe34f9be30195ec84c3e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdpyep_sitap.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.783611, -21.95, -57.823889, -10.888889]
---

# Aeropuertos

Capa vectorial infraestructura:Aeropuertos de Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infraestructura:Aeropuertos`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos)[^archive]
- **Fecha de archivado:** `2026-04-23`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-68.783611, -21.95, -57.823889, -10.888889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_infraestructura_aeropuertos`).
[^metadata]: Metadatos de infraestructura:Aeropuertos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/infraestructura_aeropuertos/datapackage.json`).
