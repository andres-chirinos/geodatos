---
type: "Dataset"
title: "Distritos Municipales de Sacaba Departamento de Cochabamba, Bolivia"
description: "El mapa muestra los límites referenciales de los distritos municipales de Sacaba del departamento de Cochabamba, se observa los distritos urbanos y rurales."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/metadata.json"
    title: "Metadatos de geonode:distrito_municipal_sacaba_cba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipales de Sacaba Departamento de Cochabamba, Bolivia"
    alt_label:
      - "geonode:distrito_municipal_sacaba_cba"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46227
      sha256: "6022b55fb8e9cf22e4efc9622384275973766d6295354a93aa49fc7ead7fab15"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114205
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45076
      sha256: "dff18d315a6a708ee2789588109b6bbc669296a7ed7ba2e75609559d9383371b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.257295, -17.510496, -65.690858, -16.762685]
---

# Distritos Municipales de Sacaba Departamento de Cochabamba, Bolivia

El mapa muestra los límites referenciales de los distritos municipales de Sacaba del departamento de Cochabamba, se observa los distritos urbanos y rurales.

## Ficha técnica

- **Capa original:** `geonode:distrito_municipal_sacaba_cba`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.257295, -17.510496, -65.690858, -16.762685]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distrito_municipal_sacaba_cba`).
[^metadata]: Metadatos de geonode:distrito_municipal_sacaba_cba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distrito_municipal_sacaba_cba/datapackage.json`).
