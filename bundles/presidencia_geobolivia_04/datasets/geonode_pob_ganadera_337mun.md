---
type: "Dataset"
title: "Mapa de población de ganado bovino por municipios"
description: "El mapa refleja el detalle de la población de ganado bovino (Nro de cabezas) por municipios en el país. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con información de la población ganadera del año 2006, Encuesta nacional agropecuaria del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/metadata.json"
    title: "Metadatos de geonode:pob_ganadera_337mun en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de población de ganado bovino por municipios"
    alt_label:
      - "geonode:pob_ganadera_337mun"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9748649
      sha256: "87d34bb9841bca8eee746ac825689633f88f23dc7782afd769a4b772e2307480"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24886350
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2073993
      sha256: "c68056a6180ae2bef8afd7c995f7520a4b342f296f254308b92cd68677f16759"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.454849, -9.669644]
---

# Mapa de población de ganado bovino por municipios

El mapa refleja el detalle de la población de ganado bovino (Nro de cabezas) por municipios en el país. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con información de la población ganadera del año 2006, Encuesta nacional agropecuaria del año 2008 y datos de la campaña de vacunación 2010, a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:pob_ganadera_337mun`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.454849, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_ganadera_337mun`).
[^metadata]: Metadatos de geonode:pob_ganadera_337mun en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_ganadera_337mun/datapackage.json`).
