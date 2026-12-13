---
type: "Dataset"
title: "Mapa de Equipamientos Representativos del Municipio de La Paz"
description: "El presenta información espacial de los equipamientos mas representativos en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/metadata.json"
    title: "Metadatos de geonode:equipamientos_representativoswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Equipamientos Representativos del Municipio de La Paz"
    alt_label:
      - "geonode:equipamientos_representativoswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 79410
      sha256: "0c9a23088190af0f94564ce733786dae4afaa0317a2e82a73d837ed084129f5e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 244803
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39091
      sha256: "98ea3e26c81b5fde6398c6e1cacaebd7cfdb666af6e8b7d15ee32cda37ff81fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.162589, -16.574872, -68.063542, -16.449971]
---

# Mapa de Equipamientos Representativos del Municipio de La Paz

El presenta información espacial de los equipamientos mas representativos en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:equipamientos_representativoswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.162589, -16.574872, -68.063542, -16.449971]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_equipamientos_representativoswgs84`).
[^metadata]: Metadatos de geonode:equipamientos_representativoswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_equipamientos_representativoswgs84/datapackage.json`).
