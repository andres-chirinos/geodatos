---
type: "Dataset"
title: "Productividad Anual de Biomasa en Bolivia"
description: "Mapa de Productividad Anual de Biomasa en Bolivia (m3/km2/año), oferta en términos de combustible primario (leña, estiércol, bagazo). Elaborado por Proleña 2010. Información obtenida del Viceministerio de Electricidad y Energías Alternativas VMEEA de fecha 27 de noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/metadata.json"
    title: "Metadatos de geonode:potencial_biomasa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Productividad Anual de Biomasa en Bolivia"
    alt_label:
      - "geonode:potencial_biomasa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 55305
      sha256: "5c358e271f85c99b9271cfd293c2fdb28699b66460f08d741490fad6f3ddb5ee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98503
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43324
      sha256: "fc5dd164406011ed92f32207164a4d161cd73418a5b0ace1e1e718ed88756c3e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640762, -22.896133, -57.458096, -9.680567]
---

# Productividad Anual de Biomasa en Bolivia

Mapa de Productividad Anual de Biomasa en Bolivia (m3/km2/año), oferta en términos de combustible primario (leña, estiércol, bagazo). Elaborado por Proleña 2010. Información obtenida del Viceministerio de Electricidad y Energías Alternativas VMEEA de fecha 27 de noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:potencial_biomasa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-69.640762, -22.896133, -57.458096, -9.680567]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_potencial_biomasa`).
[^metadata]: Metadatos de geonode:potencial_biomasa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_potencial_biomasa/datapackage.json`).
