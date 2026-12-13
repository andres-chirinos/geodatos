---
type: "Dataset"
title: "Mapa de autoidentificación aymara por comunidades, 2001"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas aymaras (datos del Censo Nacional de Población y Vivienda 2001), por comunidad. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/metadata.json"
    title: "Metadatos de geonode:aut_aymara en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de autoidentificación aymara por comunidades, 2001"
    alt_label:
      - "geonode:aut_aymara"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9027713
      sha256: "1f70f2612b41c8699047f07b59cad8ca52ca2e179201c593598ac65d797c79f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30949931
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5869322
      sha256: "894efdb630f557b6363d53b6e2cd2d1b6d2d00650e04d90c706a30be80a5fc51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Mapa de autoidentificación aymara por comunidades, 2001

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas aymaras (datos del Censo Nacional de Población y Vivienda 2001), por comunidad. Creado por el Centro para el Desarrollo y el Medio Ambiente de la Universidad de Berna (Suiza) en el marco de una consultoría para el Programa Nacional BioCulturas, apoyado por la Agencia Suiza para el Desarrollo y la Cooperación COSUDE.

## Ficha técnica

- **Capa original:** `geonode:aut_aymara`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aut_aymara`).
[^metadata]: Metadatos de geonode:aut_aymara en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aut_aymara/datapackage.json`).
