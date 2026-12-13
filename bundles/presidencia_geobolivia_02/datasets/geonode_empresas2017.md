---
type: "Dataset"
title: "Unidades Económicas 2015 a nivel municipal"
description: "El mapa representa el total de unidades economicas (empresas): Grande, Micro y Pyme que existe por municipio, en base a la información de ASFI, INE, FUNDEMEPRESA. Elaborado por UDAPRO con datos hasta 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_empresas2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_empresas2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/metadata.json"
    title: "Metadatos de geonode:empresas2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Económicas 2015 a nivel municipal"
    alt_label:
      - "geonode:empresas2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_empresas2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_empresas2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10393670
      sha256: "bf9199c2752d9fa6af4c539def53fa0aead69b61192a580e731fc3c6b49e6072"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_empresas2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27064636
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_empresas2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2138189
      sha256: "5c7aac60fbd8dfce893c724e0ab1462d68c16a770de19486d7e3a8ce141c4406"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.035251, -22.906852, -57.454855, -9.669758]
---

# Unidades Económicas 2015 a nivel municipal

El mapa representa el total de unidades economicas (empresas): Grande, Micro y Pyme que existe por municipio, en base a la información de ASFI, INE, FUNDEMEPRESA. Elaborado por UDAPRO con datos hasta 2015.

## Ficha técnica

- **Capa original:** `geonode:empresas2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_empresas2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_empresas2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-70.035251, -22.906852, -57.454855, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_empresas2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_empresas2017`).
[^metadata]: Metadatos de geonode:empresas2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_empresas2017/datapackage.json`).
