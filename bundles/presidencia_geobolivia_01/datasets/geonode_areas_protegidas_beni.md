---
type: "Dataset"
title: "Áreas Protegidas Departamento del Beni_ Bolivia 2020"
description: "El mapa muestra las 19 áreas protegidas que se encuentran en el departamento del Beni, según las categorías: Nacional, Departamental, Municipal y privada, considerada en el Plan de uso del Suelo Beni. El Convenio sobre la Diversidad Biológica (CBD) define un área protegida como: “un área geográfica…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/metadata.json"
    title: "Metadatos de geonode:areas_protegidas_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Protegidas Departamento del Beni_ Bolivia 2020"
    alt_label:
      - "geonode:areas_protegidas_beni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 423034
      sha256: "3a97ef5d2d9725715d3da81be082dc80bbee1efe9be4e9c60e5e4cc25f1565e7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 920011
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68955
      sha256: "acb7217246d08e1bc6a9464c742ffd766c09b522d91c8c93abf0fa542eb7f342"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.566214, -16.786974, -61.51372, -10.799371]
---

# Áreas Protegidas Departamento del Beni_ Bolivia 2020

El mapa muestra las 19 áreas protegidas que se encuentran en el departamento del Beni, según las categorías: Nacional, Departamental, Municipal y privada, considerada en el Plan de uso del Suelo Beni. El Convenio sobre la Diversidad Biológica (CBD) define un área protegida como: “un área geográficamente definida que esta designada o regulada y gestionada para lograr específicos objetivos de conservación”. Información obtenida del Viceministerio de Tierra a octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:areas_protegidas_beni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-67.566214, -16.786974, -61.51372, -10.799371]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_protegidas_beni`).
[^metadata]: Metadatos de geonode:areas_protegidas_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_protegidas_beni/datapackage.json`).
