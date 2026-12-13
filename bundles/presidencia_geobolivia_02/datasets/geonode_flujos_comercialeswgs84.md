---
type: "Dataset"
title: "Mapa de Flujos Comerciales en el Municpio de La Paz"
description: "El mapa presenta informacion espacial de la dinamica de los flujos comerciales que existen en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/metadata.json"
    title: "Metadatos de geonode:flujos_comercialeswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Flujos Comerciales en el Municpio de La Paz"
    alt_label:
      - "geonode:flujos_comercialeswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2399
      sha256: "f1bcc71e0e5f20ab51fb218f6fefe12091680c50bf0d572a5d985c7801e92521"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1785
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17886
      sha256: "79f43da0d7a8289eca9c67fcde80d0dfb0ccba9adb2b65be7156c98317ecf18f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.106529, -16.457139, -67.680836, -15.70341]
---

# Mapa de Flujos Comerciales en el Municpio de La Paz

El mapa presenta informacion espacial de la dinamica de los flujos comerciales que existen en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:flujos_comercialeswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.106529, -16.457139, -67.680836, -15.70341]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujos_comercialeswgs84`).
[^metadata]: Metadatos de geonode:flujos_comercialeswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujos_comercialeswgs84/datapackage.json`).
