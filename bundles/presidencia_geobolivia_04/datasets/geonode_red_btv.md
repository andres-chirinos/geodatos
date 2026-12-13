---
type: "Dataset"
title: "Localización a nivel nacional de antenas de comunicación de Bolivia Tv."
description: "El mapa presenta la ubicación de antenas de comunicación de Bolivia TV en territorio nacional, institución orientada a la producción y difusión de contenido plural y noticioso en beneficio social para los bolivianos y bolivianas. Elaborado por Bolivia TV en base a la georreferenciación de puntos co…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_btv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_btv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/metadata.json"
    title: "Metadatos de geonode:red_btv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización a nivel nacional de antenas de comunicación de Bolivia Tv."
    alt_label:
      - "geonode:red_btv"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_btv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_btv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10876
      sha256: "509a934155abdbf93adf09d6e8026b23353cb74c23d5c01111c3a99907e0982a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_btv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31472
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_btv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24959
      sha256: "dd0d156b4b8ab882410e7a2ffd090e06004ec871d20e94171a5eef38ba3746ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.446417, -22.728352, -57.708964, -10.38933]
---

# Localización a nivel nacional de antenas de comunicación de Bolivia Tv.

El mapa presenta la ubicación de antenas de comunicación de Bolivia TV en territorio nacional, institución orientada a la producción y difusión de contenido plural y noticioso en beneficio social para los bolivianos y bolivianas.  Elaborado por Bolivia TV en base a la georreferenciación de puntos con GPS en el año 2015.

## Ficha técnica

- **Capa original:** `geonode:red_btv`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_btv`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_btv)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 165
- **Extensión WGS84:** `[-69.446417, -22.728352, -57.708964, -10.38933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_btv) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_btv`).
[^metadata]: Metadatos de geonode:red_btv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_btv/datapackage.json`).
