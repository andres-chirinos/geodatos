---
type: "Dataset"
title: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo_ periodo 2012-2022"
description: "Este indicador establece el número de estudiantes, por cada 100 personas de 17 años, que egresan de sexto de primaria teniendo la edad teórica para cursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación superior en la siguiente gestión. F…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_t_net"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_t_net)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/metadata.json"
    title: "Metadatos de geonode:t_net en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo_ periodo 2012-2022"
    alt_label:
      - "geonode:t_net"
      - "geodatosbolivia_presidencia_geobolivia_geonode_t_net"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_t_net/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2467404
      sha256: "2bde9cca9e58cfb8d162485593f1b3c86c4f6480e0754d8259232070d9ad4fc8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_t_net/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5072265
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_t_net/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215164
      sha256: "82424d37ff9fe0ecfb6277c60c6274c9e91680b07f36e4536aa114596a281005"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo_ periodo 2012-2022

Este indicador establece el número de estudiantes, por cada 100 personas de 17 años, que egresan de sexto de primaria teniendo la edad teórica para cursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación superior en la siguiente gestión.  FUENTE: Ministerio de Educación (Registros administrativos); Instituto Nacional de Estadística (Proyecciones de población).

## Ficha técnica

- **Capa original:** `geonode:t_net`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_t_net`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_t_net)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_t_net) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_t_net`).
[^metadata]: Metadatos de geonode:t_net en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_t_net/datapackage.json`).
