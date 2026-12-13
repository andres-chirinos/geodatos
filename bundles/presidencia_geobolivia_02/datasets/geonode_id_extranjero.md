---
type: "Dataset"
title: "Mapa de comunidades que hablan un idioma extranjero_ 2001"
description: "Población hablante, por comunidad, capaz de expresarse en idiomas Extranjeros (datos del Censo Nacional de Población y Vivienda 2001). Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas,…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/metadata.json"
    title: "Metadatos de geonode:id_extranjero en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de comunidades que hablan un idioma extranjero_ 2001"
    alt_label:
      - "geonode:id_extranjero"
      - "geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9052534
      sha256: "a88682ba8c701029d5c3fe95911dd474595a23de419943b158a9d6aa6add6af1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33206218
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5241626
      sha256: "1d236f75a1ba943d7aef0e3bad9771ada2e601be83b25c57da7e68e19e0e85ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Mapa de comunidades que hablan un idioma extranjero_ 2001

Población hablante, por comunidad, capaz de expresarse en idiomas Extranjeros (datos del Censo Nacional de Población y Vivienda 2001). Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:id_extranjero`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_id_extranjero`).
[^metadata]: Metadatos de geonode:id_extranjero en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_id_extranjero/datapackage.json`).
