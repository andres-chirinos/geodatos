---
type: "Dataset"
title: "Área Protegida \"El Cóndor\" D-5 - GAM Oruro"
description: "Información Geográfica del Área Protegida \"El Cóndor\" D-5 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, sus particularidades y riquezas medioambientales, culturales y centros turísticos, objetos de ritos, ceremonias andinas…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/metadata.json"
    title: "Metadatos de geonode:mmaya_elcondor en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida \"El Cóndor\" D-5 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_elcondor"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2343
      sha256: "f2a688115203225c651cf2e4bb8403e130ebdb399c6a1990d1f587cee3008b05"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 667
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16946
      sha256: "c36b0e8114c85ac8efcf8782fdcb807de5592d1f14a5911659c55ca43e9e2c88"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.125507, -17.979533, -67.124285, -17.978593]
---

# Área Protegida "El Cóndor" D-5 - GAM Oruro

Información Geográfica del Área Protegida "El Cóndor" D-5 creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Con el fin de garantizar su conservación, sus particularidades y riquezas medioambientales, culturales y centros turísticos, objetos de ritos, ceremonias andinas y religiosas.

## Ficha técnica

- **Capa original:** `geonode:mmaya_elcondor`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.125507, -17.979533, -67.124285, -17.978593]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_elcondor`).
[^metadata]: Metadatos de geonode:mmaya_elcondor en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_elcondor/datapackage.json`).
