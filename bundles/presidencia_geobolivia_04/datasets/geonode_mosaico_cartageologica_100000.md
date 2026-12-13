---
type: "Dataset"
title: "Mosaico de cartas geológicas escala 1:100000 - SERGEOTECMIN"
description: "Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/metadata.json"
    title: "Metadatos de geonode:mosaico_cartageologica_100000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de cartas geológicas escala 1:100000 - SERGEOTECMIN"
    alt_label:
      - "geonode:mosaico_cartageologica_100000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1854734
      sha256: "2cc9b5a0097cdd7c55a4658c1d968cbb57ea9b24fb5e3b1f3c0df6b11211b02e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5470229
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 234628
      sha256: "0c43eb6d5ea1c406214f265983c3b9c0782824ee6ed37ee9f60042e17e82d91a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Mosaico de cartas geológicas escala 1:100000 - SERGEOTECMIN

Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:mosaico_cartageologica_100000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 766
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mosaico_cartageologica_100000`).
[^metadata]: Metadatos de geonode:mosaico_cartageologica_100000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mosaico_cartageologica_100000/datapackage.json`).
