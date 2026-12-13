---
type: "Dataset"
title: "Localización de Radio Bases de Telefonía Móvil Bolivia_ 2017"
description: "Información geográfica que establece la localización de Radio Bases de los Operadores que brindan el servicio de Telefonía Celular en el Estado Plurinacional de Bolivia. una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información ent…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/metadata.json"
    title: "Metadatos de geonode:radiobase2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Radio Bases de Telefonía Móvil Bolivia_ 2017"
    alt_label:
      - "geonode:radiobase2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 727239
      sha256: "74320a40ef473a5d4d0085d3000914b1fd5df2466610da699888756a352ef28c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11826673
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 183821
      sha256: "1a5860535758105c4b7d455975105888e5eaec3f9bd3171b32cc83574670cdf5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.557278, -22.740194, -57.712785, -10.058722]
---

# Localización de Radio Bases de Telefonía Móvil Bolivia_ 2017

Información geográfica que establece la localización de Radio Bases de los Operadores que brindan el servicio de Telefonía Celular en el Estado Plurinacional de Bolivia. una radio base se constituye en un elemento importante dentro de un sistema de telefonía celular ya que transmite información entre la celda, la estación de control y conmutación, además de monitorear la comunicación de los usuarios. Elaborado por la Autoridad de Fiscalización y Control Social de Telecomunicaciones y Transporte a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:radiobase2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54529
- **Extensión WGS84:** `[-69.557278, -22.740194, -57.712785, -10.058722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radiobase2017`).
[^metadata]: Metadatos de geonode:radiobase2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radiobase2017/datapackage.json`).
