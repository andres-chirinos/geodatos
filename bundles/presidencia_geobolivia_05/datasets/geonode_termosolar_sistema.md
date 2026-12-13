---
type: "Dataset"
title: "Sistemas Termosolares La Paz y Oruro PERER, Bolivia 2018"
description: "El mapa muestra la provisión, instalación y puesta en funcionamiento de 64 Sistemas Termosolares (STS) calentadores de agua en Unidades Educativas y Postas de Salud del Área Rural de La Paz y Oruro. El objetivo del Programa de Electrificación Rural con Energía Renovable (PERER) es apoyar al desarro…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/metadata.json"
    title: "Metadatos de geonode:termosolar_sistema en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas Termosolares La Paz y Oruro PERER, Bolivia 2018"
    alt_label:
      - "geonode:termosolar_sistema"
      - "geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12013
      sha256: "eff4c41cf9aa714102994903f2997b8daa763cb33bbccf3ecf263b0ac1d6b550"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34339
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26824
      sha256: "6f13770b1a2287de3fe1745dd346a7e57314f136b5b8ba6fb15fa5845041e348"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.465714, -19.22733, -66.71965, -16.17476]
---

# Sistemas Termosolares La Paz y Oruro PERER, Bolivia 2018

El mapa muestra la provisión, instalación y puesta en funcionamiento de 64 Sistemas Termosolares (STS) calentadores de agua en Unidades Educativas y Postas de Salud del Área Rural de La Paz y Oruro. El objetivo del Programa de Electrificación Rural con Energía Renovable (PERER)  es apoyar al desarrollo y uso de las energías sostenibles en Bolivia, contribuyendo a promover la energía renovable a través de la provisión de servicios básicos de energía a escuelas y centros de salud, mejorando la calidad de vida de las poblaciones rurales. Información obtenida del Programa Electricidad para Vivir con Dignidad (PEVD) del Ministerio de Energías y actualizado a 15 de junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:termosolar_sistema`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 64
- **Extensión WGS84:** `[-69.465714, -19.22733, -66.71965, -16.17476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_termosolar_sistema`).
[^metadata]: Metadatos de geonode:termosolar_sistema en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_termosolar_sistema/datapackage.json`).
