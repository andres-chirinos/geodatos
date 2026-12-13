---
type: "Dataset"
title: "Mapa de estaciones de bombeo y compresión en el departamento de Tarija_ 2012"
description: "Este mapa presenta la distribución geográfica de las estaciones de bombeo y compresión que impulsan el petróleo dependiendo de la topografía por donde esta pase, las estaciones de compresión son utilizadas durante el transporte de gas ya que el gas al ser transportado pierde presión al recorrer gra…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/metadata.json"
    title: "Metadatos de geonode:estacionesplantas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de estaciones de bombeo y compresión en el departamento de Tarija_ 2012"
    alt_label:
      - "geonode:estacionesplantas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2329
      sha256: "70485b8720a4e1da132cff9dae7941768e0374fea36147c23a9f042c111e6687"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1794
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18215
      sha256: "38848b3d65e1555bb3ff9c01450775b7c2e2cdbb1ddb5f32742c2f2a57fe77da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.673917, -22.013494, -63.335227, -20.973529]
---

# Mapa de estaciones de bombeo y compresión en el departamento de Tarija_ 2012

Este mapa presenta la distribución geográfica de las estaciones de bombeo y compresión que impulsan el petróleo dependiendo de la topografía por donde esta pase, las estaciones de compresión son utilizadas durante el transporte de gas ya que el gas al ser transportado pierde presión al recorrer grandes distancias, por tanto para asegurar un flujo uniforme, el gas debe ser recomprimido en estaciones localizadas cada 60 a 80 Km. a lo largo de la ruta, en las ciudades de Yacuiba, Caraparí, Palos Blancos y Puerto Margarita, del departamento de Tarija. Esta información fue elaborada por el ministerio de Hidrocarburos a través del proyecto "Evaluación Ambiental Estratégica en Bolivia" que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) e información secundaria (Instituciones públicas y privadas).

## Ficha técnica

- **Capa original:** `geonode:estacionesplantas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.673917, -22.013494, -63.335227, -20.973529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estacionesplantas`).
[^metadata]: Metadatos de geonode:estacionesplantas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estacionesplantas/datapackage.json`).
