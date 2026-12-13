---
type: "Dataset"
title: "Regiones del Departamento de Cochabamba, Bolivia 2018"
description: "El mapa muestra las 5 regiones del Departamento de Cochabamba, que son: Metropolitana, Valles, Trópico, Cono Sur y Andina, conformado por 47 Gobiernos Municipales, Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/metadata.json"
    title: "Metadatos de geonode:cochabamba_region en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Cochabamba, Bolivia 2018"
    alt_label:
      - "geonode:cochabamba_region"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 385659
      sha256: "146ff1c65a9a73e9d0fb84d2d6ea742aeb973bdddde2684f9f25b75081c73de7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 764048
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86617
      sha256: "1627ede9f42337aa10e5f6958253d18748f09f3c738842178d469400bbfb1e13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.005742, -18.681806, -64.234106, -15.779917]
---

# Regiones del Departamento de Cochabamba, Bolivia 2018

El mapa muestra las 5 regiones del Departamento de Cochabamba, que son: Metropolitana, Valles, Trópico, Cono Sur y Andina, conformado por 47 Gobiernos Municipales, Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Información obtenida de la Asociación de Gobiernos Autónomos Municipales de Cochabamba (AMDECO) a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:cochabamba_region`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-67.005742, -18.681806, -64.234106, -15.779917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cochabamba_region`).
[^metadata]: Metadatos de geonode:cochabamba_region en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cochabamba_region/datapackage.json`).
