---
type: "Dataset"
title: "Límite de Departamentos del Estado Plurinacional de Bolivia 2015"
description: "El mapa muestra la división política-administrativa de los 9 departamentos de Bolivia, entidades subnacionales mayores en las que se subdivide el territorio del Estado Plurinacional, que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial y desde el 4 de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/metadata.json"
    title: "Metadatos de geonode:departamentos_bolivia_2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite de Departamentos del Estado Plurinacional de Bolivia 2015"
    alt_label:
      - "geonode:departamentos_bolivia_2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3314485
      sha256: "27a36587feb40a6ebb763631bd1bea7f71022855687e9a7d7df13f42a4223ef6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7133791
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 369536
      sha256: "83ae6ed699fc5a4420a200d425fc9a00e3cdf25c905641dae8deb7777b3f0d77"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Límite de Departamentos del Estado Plurinacional de Bolivia 2015

El mapa muestra la división política-administrativa de los 9 departamentos de Bolivia, entidades subnacionales mayores en las que se subdivide el territorio del Estado Plurinacional, que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial y desde el 4 de abril de 2010, cuentan con autonomía reconocida a nivel ejecutivo y legislativo pero no judicial. Dato del ex Ministerio de las Autonomías hoy Viceministerio de Autonomías, que proviene de la información de los 339 municipios del año 2015, esta información es solo de carácter referencial, puesta a disposición por GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:departamentos_bolivia_2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia_2015`).
[^metadata]: Metadatos de geonode:departamentos_bolivia_2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia_2015/datapackage.json`).
