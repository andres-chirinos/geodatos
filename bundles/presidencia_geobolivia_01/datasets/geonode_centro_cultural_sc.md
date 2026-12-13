---
type: "Dataset"
title: "Localización de centros culturales y galerías del municipio Santa Cruz de la Sierra 2017"
description: "El mapa localiza los principales centros culturales y galerías de arte que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/metadata.json"
    title: "Metadatos de geonode:centro_cultural_sc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de centros culturales y galerías del municipio Santa Cruz de la Sierra 2017"
    alt_label:
      - "geonode:centro_cultural_sc"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2897
      sha256: "d3681b4e23b3872a036d8a19ee45b8b904ecc94dd0119accb273be04179f659b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3981
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17796
      sha256: "9d9571b61c33f3327e3de2c6f4094c6a9110f13dc2a1ac8e2ad3cddeebcfb23f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.224623, -17.830863, -63.118113, -17.769539]
---

# Localización de centros culturales y galerías del municipio Santa Cruz de la Sierra 2017

El mapa localiza los principales centros culturales y galerías de arte que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, información obtenida de la página web del  Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:centro_cultural_sc`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-63.224623, -17.830863, -63.118113, -17.769539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centro_cultural_sc`).
[^metadata]: Metadatos de geonode:centro_cultural_sc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centro_cultural_sc/datapackage.json`).
