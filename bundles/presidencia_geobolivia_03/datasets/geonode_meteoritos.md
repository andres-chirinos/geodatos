---
type: "Dataset"
title: "Zonas de impactos de meteoritos en la superficie de la tierra, 2013"
description: "Este mapa nos muestra las zonas de impactos de meteoritos caídos sobre la superficie de la tierra, el mismo fue elaborado con registros de todos los meteoritos caídos sobre la superficie terrestre en la historia, además contiene información sobre cada cráter y restos de meteoritos encontrados. Así…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_meteoritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_meteoritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/metadata.json"
    title: "Metadatos de geonode:meteoritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de impactos de meteoritos en la superficie de la tierra, 2013"
    alt_label:
      - "geonode:meteoritos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_meteoritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_meteoritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1275264
      sha256: "41715eb862aca712afa860ce4f24d75dea545f4afc69393c6161e4e50360dd28"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_meteoritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17460124
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_meteoritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 170319
      sha256: "1715f2eac90920d431b23a0912d3e56c55ee4aaf9fa5df843c5a3b82127741d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-165.43333, -87.36667, 178.2, 81.16667]
---

# Zonas de impactos de meteoritos en la superficie de la tierra, 2013

Este mapa nos muestra las zonas de impactos de meteoritos caídos sobre la superficie de la tierra, el mismo fue elaborado con registros de todos los meteoritos caídos sobre la superficie terrestre en la historia, además contiene información sobre cada cráter y restos de meteoritos encontrados. Así también se puede distinguir en que lugares  se registra la mayor cantidad de meteoritos encontrados, a pesar de que no existen registros para Bolivia, el más cercano se encuentra en el monte de Monturaqui en Chile. Elaborado el año 2013 por CartoDB (Base de datos geoespacial para para el desarrollo fácil de aplicaciones web).

## Ficha técnica

- **Capa original:** `geonode:meteoritos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_meteoritos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_meteoritos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34513
- **Extensión WGS84:** `[-165.43333, -87.36667, 178.2, 81.16667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_meteoritos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_meteoritos`).
[^metadata]: Metadatos de geonode:meteoritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_meteoritos/datapackage.json`).
