---
type: "Dataset"
title: "Puesto de Control y Registro del SENASAG_ 2017"
description: "El mapa muestra los puestos de control y registro del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) en el territorio nacional. Estos puestos de control son utilizados para realizar la protección sanitaria del patrimonio agropecuario y forestal a través de la inspección…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/metadata.json"
    title: "Metadatos de geonode:puesto_control2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puesto de Control y Registro del SENASAG_ 2017"
    alt_label:
      - "geonode:puesto_control2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6804
      sha256: "950b7bb3cbf921630b749aa239119d5a482883912c84360f5225c5e881b98365"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15966
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25778
      sha256: "1965061ff72123efd68e180f44e0300ba2f5917ad65f60eda744066e55ed9a97"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4446, -22.32302, -57.71082, -10.81116]
---

# Puesto de Control y Registro del SENASAG_ 2017

El mapa muestra los puestos de control y registro del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) en el territorio nacional. Estos puestos de control son utilizados para realizar la protección sanitaria del patrimonio agropecuario y forestal a través de la inspección de los productos pecuarios y agrícolas. Elaborado por SENASAG y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:puesto_control2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-69.4446, -22.32302, -57.71082, -10.81116]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puesto_control2017`).
[^metadata]: Metadatos de geonode:puesto_control2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puesto_control2017/datapackage.json`).
