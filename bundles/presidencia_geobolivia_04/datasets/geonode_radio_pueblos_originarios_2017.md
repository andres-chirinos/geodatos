---
type: "Dataset"
title: "Distribución de Radios de los Pueblos Originarios (RPO's), 2017"
description: "El mapa muestra la distribución de Radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comuni…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/metadata.json"
    title: "Metadatos de geonode:radio_pueblos_originarios_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distribución de Radios de los Pueblos Originarios (RPO's), 2017"
    alt_label:
      - "geonode:radio_pueblos_originarios_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11109
      sha256: "555f89ee0b7ed33afb3e2578e1e26ba1e928d735cff28d48e7573cac88ebafae"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34698
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26849
      sha256: "523fcf1716fac7d55a14d82aee36b86b5cfbd13047a1d18374ab0b6fc3817b60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.566223, -22.733028, -57.805088, -10.52193]
---

# Distribución de Radios de los Pueblos Originarios (RPO's), 2017

El mapa muestra la distribución de Radios de los Pueblos Originarios, también conocidas como RPO's, componente de la Red Nacional de los Pueblos Indígenas y Originarios a nivel nacional, que corresponden a localidades en las que se registra la implementación de una radio de carácter social o comunitaria. Elaborado por GeoBolivia en base a datos de 96 RPO's proporcionadas por el Ministerio de Comunicación en agosto de 2017.

## Ficha técnica

- **Capa original:** `geonode:radio_pueblos_originarios_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-69.566223, -22.733028, -57.805088, -10.52193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_radio_pueblos_originarios_2017`).
[^metadata]: Metadatos de geonode:radio_pueblos_originarios_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_radio_pueblos_originarios_2017/datapackage.json`).
