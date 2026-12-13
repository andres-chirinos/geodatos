---
type: "Dataset"
title: "Mapa de Localización de Entidades del Estado Ciudad de La Paz, 2017"
description: "El mapa representa la localización de instituciones del Órgano Legislativo, Órgano Ejecutivo (Ministerios, Viceministerios, Entidades; Autárquicas, Descentralizadas y Empresas) y Órgano Electoral del Estado Plurinacional de Bolivia que se encuentran en la Ciudad de La Paz. Elaborado en base al “Map…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/metadata.json"
    title: "Metadatos de geonode:estado_entidades2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Localización de Entidades del Estado Ciudad de La Paz, 2017"
    alt_label:
      - "geonode:estado_entidades2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25191
      sha256: "9a9a8ef0918ddfe474b02f9588e5e57c534d8b13b9ad2ef45e21577e54d120e1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95206
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22659
      sha256: "812eb1d3983040d507ed70fdf1c8a661571e1b18896642bd5cf3811b1449c073"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.194177, -16.544949, -68.070849, -16.455027]
---

# Mapa de Localización de Entidades del Estado Ciudad de La Paz, 2017

El mapa representa la localización de instituciones del Órgano Legislativo, Órgano Ejecutivo (Ministerios, Viceministerios, Entidades; Autárquicas, Descentralizadas y Empresas) y Órgano Electoral del Estado Plurinacional de Bolivia que se encuentran en la Ciudad de La Paz.  Elaborado en base al “Mapa de Localización de entidades del Estado Plurinacional de Bolivia, 2014” por la Agencia para el Desarrollo de la Sociedad de la Información (ADSIB) y GeoBolivia, actualizado por la Agencia de Gobierno Electrónico y Tecnologías de Información y Comunicación (AGETIC) hasta el 4 de octubre de 2017.

## Ficha técnica

- **Capa original:** `geonode:estado_entidades2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 200
- **Extensión WGS84:** `[-68.194177, -16.544949, -68.070849, -16.455027]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_entidades2017`).
[^metadata]: Metadatos de geonode:estado_entidades2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_entidades2017/datapackage.json`).
