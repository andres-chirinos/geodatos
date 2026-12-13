---
type: "Dataset"
title: "LIMITES DEPARTAMENTALES DE BOLIVIA"
description: "Identificacion geografica de los limites departamentales, descripcion de codigos y superfcies, datos de interes nacional. Informacion de limites politicos administrativos departamentales a nivel nacional. REQUIRED: A brief narrative summary of the data set. REQUIRED: A summary of the intentions wit…"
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
    resource: "https://archive.org/details/geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/metadata.json"
    title: "Metadatos de fondo-de-mapa:limitesdepartamentales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LIMITES DEPARTAMENTALES DE BOLIVIA"
    alt_label:
      - "fondo-de-mapa:limitesdepartamentales"
      - "geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2627112
      sha256: "baeddde35305d380954bc4f0fe73d5888bac6ff7660f8208a20536688d01075a"
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6888493
    - ref: "https://archive.org/download/geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 378611
      sha256: "8ba0a8a383e912159dd95a1405ee5488828966aa066909e4035ca8a2eb62669b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644826, -22.90657, -57.454434, -9.669634]
---

# LIMITES DEPARTAMENTALES DE BOLIVIA

Identificacion geografica de los limites departamentales, descripcion de codigos y superfcies, datos de interes nacional.

Informacion de limites politicos administrativos departamentales a nivel nacional.

REQUIRED: A brief narrative summary of the data set.

REQUIRED: A summary of the intentions with which the data set was developed.

## Ficha técnica

- **Capa original:** `fondo-de-mapa:limitesdepartamentales`[^metadata]
- **Fuente:** [Sistema Territorial de Apoyo a la Producción (SITAP) del Ministerio de Desarrollo Productivo y Economía Plural](../services/mdpyep_sitap.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales`](https://archive.org/details/geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644826, -22.90657, -57.454434, -9.669634]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales) (`https://archive.org/details/geodatosbolivia_mdpyep_sitap_fondo_de_mapa_limitesdepartamentales`).
[^metadata]: Metadatos de fondo-de-mapa:limitesdepartamentales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdpyep_sitap/fondo_de_mapa_limitesdepartamentales/datapackage.json`).
