---
type: "Dataset"
title: "Localización de Entidades Bancarias en Bolivia_ 2018"
description: "El mapa muestra la distribución espacial de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro crédito…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/metadata.json"
    title: "Metadatos de geonode:asfi2018geo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Entidades Bancarias en Bolivia_ 2018"
    alt_label:
      - "geonode:asfi2018geo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 975536
      sha256: "7dda73ebc80f05b485f58cd9f118f18bf12ead3d38cacce0d46de42c7ccd912b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5832321
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 161298
      sha256: "be5fbb3b585db80ad7f91d49d37394eeadfc06a3af8a481a2cb378766ad36c30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.740447, -57.708011, -10.607155]
---

# Localización de Entidades Bancarias en Bolivia_ 2018

El mapa muestra la distribución espacial de: Agencias, Oficinas, Cajeros Automáticos Externo Internos, Cajeros Automáticos para Personas con Discapacidad, Puntos de Atención, Sucursales y Ventanillas, de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro créditos en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo 2018.

## Ficha técnica

- **Capa original:** `geonode:asfi2018geo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11694
- **Extensión WGS84:** `[-69.448425, -22.740447, -57.708011, -10.607155]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi2018geo`).
[^metadata]: Metadatos de geonode:asfi2018geo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2018geo/datapackage.json`).
