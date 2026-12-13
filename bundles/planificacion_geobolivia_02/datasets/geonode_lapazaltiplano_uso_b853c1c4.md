---
type: "Dataset"
title: "Uso actual del suelo de la cuenca del altiplano del departamento de La Paz (1998)"
description: "El uso actual de la tierra en la cuenca del altiplano del departamento de La Paz está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada. Procesado por el…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/metadata.json"
    title: "Metadatos de geonode:lapazaltiplano_uso_b853c1c4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso actual del suelo de la cuenca del altiplano del departamento de La Paz (1998)"
    alt_label:
      - "geonode:lapazaltiplano_uso_b853c1c4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 356056
      sha256: "be2c9cc3813e29604d8e30387b943e33d516bd90a4ec7785ec8c135927ae8471"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1193445
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 252706
      sha256: "3080bd8905011d4d384f183da193312e692e431406535170d8fa771c03e92202"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643982, -18.059971, -67.46138, -14.655476]
---

# Uso actual del suelo de la cuenca del altiplano del departamento de La Paz (1998)

El uso actual de la tierra en la cuenca del altiplano del departamento de La Paz está representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada. Procesado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG en el año 1998 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lapazaltiplano_uso_b853c1c4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 299
- **Extensión WGS84:** `[-69.643982, -18.059971, -67.46138, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lapazaltiplano_uso_b853c1c4`).
[^metadata]: Metadatos de geonode:lapazaltiplano_uso_b853c1c4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lapazaltiplano_uso_b853c1c4/datapackage.json`).
