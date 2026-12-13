---
type: "Dataset"
title: "Estaciones de servicio de Bolivia, 2013"
description: "Este mapa presenta la localización de estaciones de servicio en todo el territorio nacional, identificando el tipo de carburantes que suministra cada una de las estaciones (gasolina, diésel o GNV). Elaborado con datos actualizados a mayo de 2013 proporcionados por la Agencia Nacional de Hidrocarbur…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/metadata.json"
    title: "Metadatos de geonode:estacion_servicio_anh_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de servicio de Bolivia, 2013"
    alt_label:
      - "geonode:estacion_servicio_anh_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 82819
      sha256: "cd08f1e7634bc06eb6bb256e2e5571437f2388c3098a586217a5a2050a20d88f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 459048
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46519
      sha256: "11af3c2e7e217a64aa109d29e8ba64c0fdaff822f22df700b247105eaaf13651"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.12273, -22.73658, -57.71272, -10.81475]
---

# Estaciones de servicio de Bolivia, 2013

Este mapa presenta la localización de estaciones de servicio en todo el territorio nacional, identificando el tipo de carburantes que suministra cada una de las estaciones (gasolina, diésel o GNV). Elaborado con datos actualizados a mayo de 2013 proporcionados por la Agencia Nacional de Hidrocarburos (ANH), entidad encargada de regular, supervisar, controlar y fiscalizar la cadena de hidrocarburos hasta la comercialización de los mismos, verificando el cumplimiento de las obligaciones de los regulados, los derechos de los usuarios y de los consumidores.

## Ficha técnica

- **Capa original:** `geonode:estacion_servicio_anh_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 571
- **Extensión WGS84:** `[-69.12273, -22.73658, -57.71272, -10.81475]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacion_servicio_anh_2013`).
[^metadata]: Metadatos de geonode:estacion_servicio_anh_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacion_servicio_anh_2013/datapackage.json`).
