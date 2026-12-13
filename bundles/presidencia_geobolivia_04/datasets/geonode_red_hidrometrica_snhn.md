---
type: "Dataset"
title: "Red hidrométrica del Servicio Nacional de Hidrografía Naval Bolivia 2012"
description: "El mapa muestra la ubicación de las Estaciones Hidrométricas con las que cuenta el Servicio Nacional de Hidrografía Naval SNHN institución dependiente del Ministerio de Defensa de Bolivia. Una estación hidrométrica es una estación en la cual se obtienen datos sobre el agua de ríos lagos o embalses…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/metadata.json"
    title: "Metadatos de geonode:red_hidrometrica_snhn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red hidrométrica del Servicio Nacional de Hidrografía Naval Bolivia 2012"
    alt_label:
      - "geonode:red_hidrometrica_snhn"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9793
      sha256: "5809e7ee56552d94c2efb76d27e0fb907eb1992defc493094ef3e5694509a6f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23464
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30016
      sha256: "f3828061937f7d954d9b4edcd6359cd50e5b4b863f5850b247949caaa7b93000"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.24667, -22.73149, -57.59779, -9.67206]
---

# Red hidrométrica del Servicio Nacional de Hidrografía Naval Bolivia 2012

El mapa muestra la ubicación de las Estaciones Hidrométricas con las que cuenta el Servicio Nacional de Hidrografía Naval SNHN institución dependiente del Ministerio de Defensa de Bolivia. Una estación hidrométrica es una estación en la cual se obtienen datos sobre el agua de ríos lagos o embalses referidos a uno o más de los elementos siguientes: nivel caudal transporte y depósito de los sedimentos temperatura del agua y otras propiedades físicas del agua como ser las características de una capa de hielo y las propiedades químicas del agua.

## Ficha técnica

- **Capa original:** `geonode:red_hidrometrica_snhn`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.24667, -22.73149, -57.59779, -9.67206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_hidrometrica_snhn`).
[^metadata]: Metadatos de geonode:red_hidrometrica_snhn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_hidrometrica_snhn/datapackage.json`).
