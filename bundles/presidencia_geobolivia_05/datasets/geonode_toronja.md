---
type: "Dataset"
title: "Producción de Toronja en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, entre el centro, sur y este. También existe una zona de producción con po…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_toronja"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_toronja)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/metadata.json"
    title: "Metadatos de geonode:toronja en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Toronja en el Departamento de La Paz"
    alt_label:
      - "geonode:toronja"
      - "geodatosbolivia_presidencia_geobolivia_geonode_toronja"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_toronja/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 642725
      sha256: "4de4baef58029f1d5a2f701e3f7b08703da27017fa0c3d20aee5d7e54f32e494"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_toronja/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1464305
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_toronja/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97891
      sha256: "c7b4fd8b2f8de29015398d3c7db188ef2da7840c9d98d8db4efc00c39818f183"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.115222, -16.795469, -66.795423, -11.849681]
---

# Producción de Toronja en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican entre las zonas de la Amazonia, los Yungas del Norte y los Valles Cerrados del Departamento. La zona de mayor producción potencial se ubica en la zona de los Yungas del Norte, entre el centro, sur y este. También existe una zona de producción con potencial en el sur-este de la zona de la Amazonia. Los municipios de Palos Blancos, San Buenaventura, Teoponte y Guanay, representan a los municipios con mayor producción de toronja, con el 89% del total. Sobresale como principal productor de toronja el municipio de Palos Blancos con el 73% de la producción en el departamento.

## Ficha técnica

- **Capa original:** `geonode:toronja`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_toronja`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_toronja)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.115222, -16.795469, -66.795423, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_toronja) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_toronja`).
[^metadata]: Metadatos de geonode:toronja en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_toronja/datapackage.json`).
