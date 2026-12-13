---
type: "Dataset"
title: "Mapa de Uso actual del suelo de la cuenca del altiplano del departamento de La Paz, 1998"
description: "El uso actual de la tierra en la cuenca del altiplano del departamento de La Paz está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada. Procesado por el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/metadata.json"
    title: "Metadatos de geonode:lapazaltiplano_uso en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Uso actual del suelo de la cuenca del altiplano del departamento de La Paz, 1998"
    alt_label:
      - "geonode:lapazaltiplano_uso"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 373580
      sha256: "022a6443d5a49c4d6c27d26e64dd8a404b5f01b2e2281fcc8ca1112cb96097e7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1192058
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 252706
      sha256: "3080bd8905011d4d384f183da193312e692e431406535170d8fa771c03e92202"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643982, -18.059971, -67.46138, -14.655476]
---

# Mapa de Uso actual del suelo de la cuenca del altiplano del departamento de La Paz, 1998

El uso actual de la tierra en la cuenca del altiplano del departamento de La Paz está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada. Procesado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG en el año 1998 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lapazaltiplano_uso`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 299
- **Extensión WGS84:** `[-69.643982, -18.059971, -67.46138, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lapazaltiplano_uso`).
[^metadata]: Metadatos de geonode:lapazaltiplano_uso en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lapazaltiplano_uso/datapackage.json`).
