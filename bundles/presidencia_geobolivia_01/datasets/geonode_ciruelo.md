---
type: "Dataset"
title: "Producción de Ciruelo en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las zonas de los Valles Cerrados y parte del Altiplano. La zona de producción con potencial se ubica al sur-este de la zona de los Valles Cerrados. Los municipios de Sapahaqui, Palca y Luribay, representan los municipios con mayor producción d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ciruelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ciruelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/metadata.json"
    title: "Metadatos de geonode:ciruelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Ciruelo en el Departamento de La Paz"
    alt_label:
      - "geonode:ciruelo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ciruelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ciruelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179855
      sha256: "3b076a1ba01cd674bcfdb5642efde07f51bf1fc9451ebd0415ff38898a56d812"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ciruelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 365601
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ciruelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52555
      sha256: "e74dda0f1d61afad9b6182c2b602fccad0a10829f8155d5dc0909df8a127c1a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192143, -17.63193, -66.815678, -15.251429]
---

# Producción de Ciruelo en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las zonas de los Valles Cerrados y parte del Altiplano. La zona de producción con potencial se ubica al sur-este de la zona de los Valles Cerrados. Los municipios de Sapahaqui, Palca y Luribay, representan los municipios con mayor producción de ciruelo, representan el 99% de la producción total del departamento.

## Ficha técnica

- **Capa original:** `geonode:ciruelo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ciruelo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ciruelo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-69.192143, -17.63193, -66.815678, -15.251429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ciruelo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ciruelo`).
[^metadata]: Metadatos de geonode:ciruelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ciruelo/datapackage.json`).
