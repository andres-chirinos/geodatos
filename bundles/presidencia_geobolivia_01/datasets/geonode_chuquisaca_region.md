---
type: "Dataset"
title: "Regiones del Departamento de Chuquisaca, Bolivia 2018"
description: "El mapa muestra las 4 regiones del Departamento de Chuquisaca que son: Chaco, Cintis, Centro y Norte, conformada por 29 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/metadata.json"
    title: "Metadatos de geonode:chuquisaca_region en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Regiones del Departamento de Chuquisaca, Bolivia 2018"
    alt_label:
      - "geonode:chuquisaca_region"
      - "geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 564307
      sha256: "3726c4416ba26de904e340a5b28a419d781cdccaa2e797d305bd8352e86bf022"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1100709
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87884
      sha256: "03e4cb2d4d2aa8ff7327de2b402e25e05957718ecc80380eb80d69c7803bfe69"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.695564, -21.517323, -62.179371, -18.347009]
---

# Regiones del Departamento de Chuquisaca, Bolivia 2018

El mapa muestra las 4 regiones del Departamento de Chuquisaca que son: Chaco, Cintis, Centro y Norte, conformada por 29 Gobiernos Municipales. Estas regiones geográficas presentan características específicas; en cultura, economía, relieve, clima, política y factores ambientales con sus diferentes especies de flora y fauna. Dato obtenido de la Asociación de Gobiernos Autónomos Municipales de Chuquisaca (AMDECH) a julio 2018.

## Ficha técnica

- **Capa original:** `geonode:chuquisaca_region`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-65.695564, -21.517323, -62.179371, -18.347009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_chuquisaca_region`).
[^metadata]: Metadatos de geonode:chuquisaca_region en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_chuquisaca_region/datapackage.json`).
