---
type: "Dataset"
title: "Cantidad de Oficialías y Oficiales de Registro Civil por Departamento_ Bolivia 2017"
description: "El mapa muestra la cantidad de oficialías y oficiales de registro civil en los 9 departamentos, las oficialías de Registro Civil, es la instancia operativa del Servicio del Registro Cívico (SERECI), a través del cual el Estado da fe sobre los hechos vitales y actos jurídicos, sujetos a registro, de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/metadata.json"
    title: "Metadatos de geonode:oficialias_oficiales_depto_oep2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Oficialías y Oficiales de Registro Civil por Departamento_ Bolivia 2017"
    alt_label:
      - "geonode:oficialias_oficiales_depto_oep2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2401263
      sha256: "cea2879fe5882cdecd1107fa648991e86d1fc29ee766c0b607826f05b83ff260"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4918864
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 192690
      sha256: "e7e0198596a4e71e2eb4067a58d9f737947caeed864bdd4406d9c8a9cde1a0c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Cantidad de Oficialías y Oficiales de Registro Civil por Departamento_ Bolivia 2017

El mapa muestra la cantidad de oficialías y oficiales de registro civil en los 9 departamentos, las oficialías de Registro Civil, es la instancia operativa del Servicio del Registro Cívico (SERECI), a través del cual el Estado da fe sobre los hechos vitales y actos jurídicos, sujetos a registro, de personas naturales. El Oficial del Registro Civil, es la persona legalmente designada, que da fe de los hechos vitales y actos jurídicos del Registro Civil de las personas naturales, por el Estado, a través del Órgano Electoral Plurinacional, y la ejerce de forma privada, bajo dependencia funcional y operativa del SERECI. Cantidad total de Oficialías de Registro es 1.105 y la cantidad de Oficiales de Registro Civil es 1.208. De los 339 municipios del país solo 276 tienen Oficiales de Registro Civil (ORC) y 63 sin ORC. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de la unidad de inspectoría general del SERECI Nacional, a octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:oficialias_oficiales_depto_oep2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficialias_oficiales_depto_oep2017`).
[^metadata]: Metadatos de geonode:oficialias_oficiales_depto_oep2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficialias_oficiales_depto_oep2017/datapackage.json`).
