---
type: "Dataset"
title: "Mosaico de fotografias aereas Puerto Suarez - Santa Cruz, 2011"
description: "Cobertura de fotografías aéreas del sector urbano y alrededores del Municipio de Puerto Suarez, Provincia German Busch del Departamento de Santa Cruz, capturadas en el año 2011 por vuelo aerofotogramétrico con una resolución espacial de 5 centímetros. Elaborado por el Servicio Nacional de Aerofotog…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/metadata.json"
    title: "Metadatos de geonode:psuarea_5cm_2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mosaico de fotografias aereas Puerto Suarez - Santa Cruz, 2011"
    alt_label:
      - "geonode:psuarea_5cm_2011"
      - "geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7055
      sha256: "1ec69fd2c95a8d3c37cfc8c3bb384c542fadc14a4f2ff5fa6418ccdce8c81b0a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27304
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22388
      sha256: "a69703dea7c3a01ea6c34feb4d8d97ec257d37257b68a36ae7bf283a457f99d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.827778, -19.006486, -57.739386, -18.949619]
---

# Mosaico de fotografias aereas Puerto Suarez - Santa Cruz, 2011

Cobertura de fotografías aéreas del sector urbano y alrededores del Municipio de Puerto Suarez, Provincia German Busch del Departamento de Santa Cruz, capturadas en el año 2011 por vuelo aerofotogramétrico con una resolución espacial de 5 centímetros. Elaborado por el Servicio Nacional de Aerofotogrametría (SNA), única entidad autorizada para realizar este tipo de trabajo aéreo.

## Ficha técnica

- **Capa original:** `geonode:psuarea_5cm_2011`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-57.827778, -19.006486, -57.739386, -18.949619]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_psuarea_5cm_2011`).
[^metadata]: Metadatos de geonode:psuarea_5cm_2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_psuarea_5cm_2011/datapackage.json`).
