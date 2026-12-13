---
type: "Dataset"
title: "Ubicación de cooperativas de ahorro y crédito en Bolivia_ 2012"
description: "El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como Cooperativas que brindan servicios de crédito y fomento a pequeñas empresas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al añ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/metadata.json"
    title: "Metadatos de geonode:cooperaivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de cooperativas de ahorro y crédito en Bolivia_ 2012"
    alt_label:
      - "geonode:cooperaivas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14168
      sha256: "8e77ebe64708fdd9711d75359c4fa76096e84ab62d1c10aab8f364d8ab479820"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 81248
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23706
      sha256: "6cda147c60f16a4b2ca5cbccf588243c1949a7fc57941d15fa13582f085593e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.753994, -22.735189, -57.710758, -10.810206]
---

# Ubicación de cooperativas de ahorro y crédito en Bolivia_ 2012

El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como Cooperativas que brindan servicios de crédito y fomento a pequeñas empresas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:cooperaivas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 213
- **Extensión WGS84:** `[-68.753994, -22.735189, -57.710758, -10.810206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cooperaivas`).
[^metadata]: Metadatos de geonode:cooperaivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cooperaivas/datapackage.json`).
